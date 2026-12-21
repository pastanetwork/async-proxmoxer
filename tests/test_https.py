import asyncio
import io
import re
import tempfile
import time
from contextlib import suppress

import aiohttp
import pytest
from aiohttp import web

from proxmoxer import AuthenticationError, ConfigurationError, ProxmoxAPI
from proxmoxer import ConnectionError as ProxmoxConnectionError
from proxmoxer.backends import https

from .fake_proxmox import DROP, FakeProxmox, error

# Characters of a real ticket, that a cookie jar would put between quotes
TICKET = "PVE:root@pam:65A1B2C3::ab/cd+ef=="
TOKENS = {"ticket": TICKET, "CSRFPreventionToken": "csrf"}
# Answer to the password of a user with two factors
CHALLENGE = {"ticket": "PVE:!tfa!abc", "CSRFPreventionToken": "x", "NeedTFA": 1}


def parse_multipart(request):
    """Names of the parts in order, and the content of each."""
    boundary = re.search("boundary=(.+)", request.headers["Content-Type"]).group(1).encode()
    parts = []
    for part in request.body.split(b"--" + boundary)[1:-1]:
        head, content = part.split(b"\r\n\r\n", 1)
        parts.append((head.decode(), content.removesuffix(b"\r\n")))
    return parts


class TestBackend:
    @pytest.mark.parametrize(
        ("host", "options", "expected"),
        [
            ("1.2.3.4", {"port": 1234}, "https://1.2.3.4:1234/api2/json"),
            ("1.2.3.4:1234", {}, "https://1.2.3.4:1234/api2/json"),
            ("1.2.3.4", {}, "https://1.2.3.4:8006/api2/json"),
            ("2001:db8::1", {"port": 1234}, "https://[2001:db8::1]:1234/api2/json"),
            ("[2001:db8::1]", {"port": 1234}, "https://[2001:db8::1]:1234/api2/json"),
            ("[2001:db8::1]:1234", {}, "https://[2001:db8::1]:1234/api2/json"),
            ("host", {"path_prefix": "path"}, "https://host:8006/path/api2/json"),
        ],
    )
    def test_base_url(self, host, options, expected):
        assert https.Backend(host, token_name="", **options).get_base_url() == expected

    def test_no_credentials(self):
        with pytest.raises(ConfigurationError, match="No valid authentication credentials"):
            https.Backend("1.2.3.4")

    def test_token_not_supported(self):
        with pytest.raises(ConfigurationError, match="PMG does not support API Token"):
            https.Backend("1.2.3.4", token_name="name", service="PMG")


class TestTokenAuth:
    @pytest.mark.parametrize(
        ("options", "expected"),
        [
            (
                {"user": "root@pam", "token_name": "name", "token_value": "value"},
                "PVEAPIToken=root@pam!name=value",
            ),
            (
                {"full_token_id": "root@pam!name", "token_value": "value"},
                "PVEAPIToken=root@pam!name=value",
            ),
            (
                {"full_token_id": "root@pam!name", "token_value": "value", "service": "PBS"},
                "PBSAPIToken=root@pam!name:value",
            ),
        ],
    )
    async def test_header(self, server, connect, options, expected):
        api = await connect(**options)
        await api.version.get()

        (request,) = server.requests
        assert request.headers["Authorization"] == expected
        assert await api.get_tokens() == (None, None)


class TestPasswordAuth:
    async def test_login(self, server, connect):
        server.on("POST", "/access/ticket", TOKENS)
        api = await connect(user="root@pam", password="secret")
        await api.version.get()
        await api.version.post()

        assert server.logins == [{"username": "root@pam", "password": "secret"}]
        assert await api.get_tokens() == (TICKET, "csrf")
        read, write = server.received()
        assert read.headers["Cookie"] == write.headers["Cookie"] == f"PVEAuthCookie={TICKET}"
        assert "CSRFPreventionToken" not in read.headers
        assert write.headers["CSRFPreventionToken"] == "csrf"

    async def test_refused(self, server, connect):
        server.on("POST", "/access/ticket", error(401, "authentication failure"))

        with pytest.raises(AuthenticationError, match="authentication failure") as exc_info:
            await connect(user="root@pam", password="secret")

        assert "secret" not in str(exc_info.value)
        assert len(server.requests) == 1

    async def test_renewal_with_the_ticket(self, server, connect):
        server.on(
            "POST", "/access/ticket", TOKENS, {"ticket": "new", "CSRFPreventionToken": "csrf2"}
        )
        api = await connect(user="root@pam", password="secret")
        api._backend.auth.birth_time = time.monotonic() - 3601

        await asyncio.gather(*(api.version.get() for _ in range(5)))

        assert [login["password"] for login in server.logins] == ["secret", TICKET]
        assert {r.headers["Cookie"] for r in server.received()} == {"PVEAuthCookie=new"}

    async def test_renewal_of_an_expired_ticket(self, server, connect):
        server.on(
            "POST",
            "/access/ticket",
            TOKENS,
            error(401, "authentication failure"),
            {"ticket": "new", "CSRFPreventionToken": "csrf2"},
        )
        api = await connect(user="root@pam", password="secret")
        api._backend.auth.birth_time = time.monotonic() - 10_000

        await api.version.get()

        assert [login["password"] for login in server.logins] == ["secret", TICKET, "secret"]
        assert server.received()[0].headers["Cookie"] == "PVEAuthCookie=new"

    @pytest.mark.parametrize(
        "challenge",
        [
            CHALLENGE,
            {"ticket": "PVE:!tfa!abc", "CSRFPreventionToken": "x"},
        ],
    )
    async def test_two_factors(self, server, connect, challenge):
        server.on("POST", "/access/ticket", challenge, TOKENS)
        api = await connect(user="root@pam", password="secret", otp="123456")

        assert server.logins[1] == {
            "username": "root@pam",
            "tfa-challenge": "PVE:!tfa!abc",
            "password": "totp:123456",
        }
        assert await api.get_tokens() == (TICKET, "csrf")

    async def test_two_factors_type(self, server, connect):
        server.on("POST", "/access/ticket", CHALLENGE, TOKENS)
        await connect(user="root@pam", password="secret", otp="abc", otptype="recovery")

        assert server.logins[1]["password"] == "recovery:abc"

    async def test_two_factors_missing(self, server, connect):
        server.on("POST", "/access/ticket", CHALLENGE)

        with pytest.raises(AuthenticationError, match="missing Two Factor"):
            await connect(user="root@pam", password="secret")

    @pytest.mark.parametrize("challenges", [[], [CHALLENGE]])
    async def test_ticket_in_a_cookie(self, server, connect, challenges):
        """As Proxmox Datacenter Manager does, with or without two factors."""
        answer = web.json_response({"data": {"username": "u", "CSRFPreventionToken": "csrf"}})
        answer.set_cookie("__Host-PDMAuthCookie", "PDM:root@pam:123")
        server.on("POST", "/access/ticket", *challenges, answer)

        api = await connect(user="root@pam", password="secret", otp="123456", service="PDM")
        await api.version.get()

        assert len(server.logins) == len(challenges) + 1
        assert server.received()[0].headers["Cookie"] == "PDMAuthCookie=PDM:root@pam:123"


class TestTLS:
    async def test_unknown_certificate_is_refused(self, server, connect):
        api = await connect(verify_ssl=True)
        with pytest.raises(aiohttp.ClientConnectorCertificateError):
            await api.version.get()

    async def test_password_with_verification(self, server, connect):
        with pytest.raises(aiohttp.ClientConnectorCertificateError):
            await connect(user="root@pam", password="secret", verify_ssl=True)

    async def test_no_verification(self, server, connect):
        server.on("POST", "/access/ticket", TOKENS)
        api = await connect(user="root@pam", password="secret", verify_ssl=False)
        assert await api.version.get() is None

    async def test_client_certificate(self, certificate, connect, server):
        strict = FakeProxmox(certificate)
        await strict.start(require_client_cert=True)
        options = {
            "user": "root@pam",
            "password": "secret",
            "otp": "123456",
            "verify_ssl": str(certificate),
        }

        try:
            for cert in (str(certificate), (str(certificate), str(certificate))):
                strict.on("POST", "/access/ticket", CHALLENGE, TOKENS)
                api = await ProxmoxAPI.create(f"127.0.0.1:{strict.port}", cert=cert, **options)
                await api.version.get()
                await api.close()
            assert (len(strict.logins), len(strict.received())) == (4, 2)

            with pytest.raises(aiohttp.ClientError):
                await ProxmoxAPI.create(f"127.0.0.1:{strict.port}", **options)
        finally:
            await strict.stop()

    @pytest.mark.parametrize("as_dict", [True, False])
    async def test_proxy(self, server, connect, as_dict):
        tunnels = []

        async def pipe(reader, writer):
            with suppress(ConnectionError):
                while data := await reader.read(65536):
                    writer.write(data)
            writer.close()

        async def handle(reader, writer):
            tunnels.append((await reader.readuntil(b"\r\n\r\n")).split(b"\r\n")[0].decode())
            up_reader, up_writer = await asyncio.open_connection("127.0.0.1", server.port)
            writer.write(b"HTTP/1.1 200 OK\r\n\r\n")
            await asyncio.gather(pipe(reader, up_writer), pipe(up_reader, writer))

        proxy = await asyncio.start_server(handle, "127.0.0.1", 0)
        url = f"http://127.0.0.1:{proxy.sockets[0].getsockname()[1]}"
        server.on("POST", "/access/ticket", CHALLENGE, TOKENS)

        api = await connect(
            user="root@pam",
            password="secret",
            otp="123456",
            proxies={"https": url} if as_dict else url,
        )
        await api.version.get()
        await api.close()
        proxy.close()

        # Two logins and a request
        assert tunnels == [f"CONNECT 127.0.0.1:{server.port} HTTP/1.1"] * 3


class FlakyConnector(aiohttp.TCPConnector):
    """Connector whose first connections fail before anything is sent."""

    failures = 1

    async def connect(self, req, traces, timeout):
        if self.failures:
            self.failures -= 1
            raise aiohttp.ClientConnectorError(req.connection_key, OSError("refused"))
        return await super().connect(req, traces, timeout)


class TestRetries:
    async def test_read_is_retried(self, server, proxmox):
        server.on("GET", "/version", DROP, DROP, {"version": "9"})
        assert await proxmox.version.get() == {"version": "9"}

    async def test_read_gives_up(self, server, proxmox):
        server.on("GET", "/version", DROP)
        with pytest.raises(aiohttp.ClientError):
            await proxmox.version.get()

    async def test_read_timeout_is_retried(self, server, connect):
        api = await connect(timeout=0.5)
        server.on("GET", "/version", 1.0, {"version": "9"})
        assert await api.version.get() == {"version": "9"}

    @pytest.mark.parametrize("method", ["post", "put", "delete"])
    async def test_write_is_sent_once(self, server, proxmox, method):
        """The server closes the connection: the change may have been applied."""
        server.on(method.upper(), "/rules/3", DROP)

        # Neither on a new connection nor on one that was already used
        for _ in range(2):
            await proxmox.version.get()
            server.requests.clear()
            with pytest.raises(aiohttp.ClientError):
                await getattr(proxmox.rules(3), method)()
            assert len(server.requests) == 1

    @pytest.mark.parametrize("method", ["post", "put", "delete"])
    async def test_write_timeout_is_not_retried(self, server, connect, method):
        api = await connect(timeout=0.3)
        server.on(method.upper(), "/rules/3", 0.6)

        with pytest.raises(asyncio.TimeoutError):
            await getattr(api.rules(3), method)()

        await asyncio.sleep(0.4)
        assert len(server.requests) == 1

    @pytest.mark.parametrize("method", ["GET", "POST", "PUT", "DELETE"])
    async def test_failed_connection_is_retried(self, server, connect, method):
        api = await connect()
        session = https.ProxmoxHttpSession(
            api._backend.auth,
            connector=FlakyConnector(ssl=https.build_ssl(str(server.certificate))),
        )
        url = api._backend.get_base_url() + "/version"

        assert (await session.request(method, url)).status_code == 200
        await session.close()
        assert len(server.requests) == 1

    async def test_upload_after_a_failed_connection(self, server, connect):
        api = await connect()
        session = https.ProxmoxHttpSession(
            api._backend.auth,
            connector=FlakyConnector(ssl=https.build_ssl(str(server.certificate))),
        )
        await session.request(
            "POST", api._backend.get_base_url() + "/upload", data={"filename": io.BytesIO(b"data")}
        )
        await session.close()

        (request,) = server.requests
        assert parse_multipart(request)[0][1] == b"data"

    async def test_error_status_is_not_retried(self, server, proxmox):
        server.on("GET", "/version", error(500, "failed"))
        with pytest.raises(Exception, match="failed"):
            await proxmox.version.get()
        assert len(server.requests) == 1


class TestSession:
    async def test_connections(self, server, proxmox):
        for _ in range(3):
            await proxmox.version.get()
        for _ in range(3):
            await proxmox.version.post()

        assert len({r.client_port for r in server.received("GET")}) == 1
        assert len({r.client_port for r in server.received("POST")}) == 3

    async def test_closed(self, proxmox):
        await proxmox.version.get()
        await proxmox.close()
        with pytest.raises(ProxmoxConnectionError):
            await proxmox.version.get()

    @pytest.mark.parametrize("command", ["echo 'hello world'", ["echo", "hello world"]])
    async def test_agent_exec(self, server, proxmox, command, monkeypatch):
        monkeypatch.setattr(https.platform, "platform", lambda: "Linux")
        await proxmox.nodes("n").qemu(100).agent.exec.post(command=command)
        assert server.received()[0].form == {"command": ["echo", "hello world"]}

    async def test_answer_that_is_not_utf8(self, server, proxmox):
        server.on("GET", "/version", web.Response(status=500, body=b"\xff\xfe"))
        with pytest.raises(Exception, match="500"):
            await proxmox.version.get()


class TestUpload:
    async def test_file(self, server, proxmox, tmp_path):
        path = tmp_path / "debian.iso"
        path.write_bytes(b"content" * 1000)

        with path.open("rb") as file_obj:
            await proxmox.storage("local").upload.post(filename=file_obj, content="iso", n=[1, 2])

        parts = parse_multipart(server.received()[0])
        # Proxmox needs the file to be the last field
        assert [re.search('name="(.+?)"', head).group(1) for head, _ in parts] == [
            "content",
            "n",
            "n",
            "filename",
        ]
        head, content = parts[-1]
        assert content == b"content" * 1000
        assert 'filename="debian.iso"' in head
        assert "application/octet-stream" in head
        assert tmp_path.name not in head

    @pytest.mark.parametrize(
        "make_value",
        [lambda f: ("other.iso", f), lambda f: ["other.iso", f]],
    )
    async def test_explicit_name(self, server, proxmox, make_value):
        await proxmox.upload.post(filename=make_value(io.BytesIO(b"x")))
        assert 'filename="other.iso"' in parse_multipart(server.received()[0])[0][0]

    async def test_temporary_file(self, server, proxmox):
        with tempfile.TemporaryFile() as file_obj:
            file_obj.write(b"abc")
            file_obj.seek(0)
            await proxmox.upload.post(filename=file_obj)
        assert parse_multipart(server.received()[0])[0][1] == b"abc"

    async def test_slow_upload(self, server, connect):
        """The timeout of the requests does not limit the time to send a file."""
        api = await connect(timeout=0.3)
        server.on("POST", "/upload", 0.6)
        await api.upload.post(filename=io.BytesIO(b"x"))

    async def test_parts_as_proxmox_reads_them(self, server, proxmox):
        """
        Proxmox parses an upload itself: it reads its fields in a fixed order, then the file,
        and only finds a part whose first header is Content-Disposition.
        """
        await proxmox.upload.post(
            filename=("x.iso", io.BytesIO(b"data")),
            checksum="abc",
            content="iso",
            **{"checksum-algorithm": "sha256"},
        )

        request = server.received()[0]
        parts = parse_multipart(request)
        assert [head.strip().split("\r\n")[0] for head, _ in parts] == [
            'Content-Disposition: form-data; name="content"',
            'Content-Disposition: form-data; name="checksum-algorithm"',
            'Content-Disposition: form-data; name="checksum"',
            'Content-Disposition: form-data; name="filename"; filename="x.iso"',
        ]
        assert [content for _, content in parts] == [b"iso", b"sha256", b"abc", b"data"]
        # Proxmox refuses the chunked encoding
        assert int(request.headers["Content-Length"]) == len(request.body)
        assert "Transfer-Encoding" not in request.headers

    async def test_file_is_sent_from_its_position(self, server, proxmox, monkeypatch):
        monkeypatch.setattr(https.MultipartBody, "chunk_size", 3)
        file_obj = io.BytesIO(b"skipped|sent in chunks")
        file_obj.seek(8)

        await proxmox.upload.post(filename=("x.iso", file_obj))

        assert parse_multipart(server.received()[0])[0][1] == b"sent in chunks"

    async def test_file_that_gets_shorter(self, tmp_path):
        path = tmp_path / "x.iso"
        path.write_bytes(b"0123456789")
        with path.open("rb") as file_obj:
            body = https.MultipartBody([], [("filename", "x.iso", file_obj)])
            with path.open("r+b") as writer:
                writer.truncate(3)

            with pytest.raises(OSError, match="got shorter"):
                async for _ in body.stream():
                    pass

    def test_names_are_escaped(self):
        body = https.MultipartBody([], [("filename", 'a"b\r\n.iso', io.BytesIO(b""))])
        assert 'filename="a%22b%0D%0A.iso"' in body._pieces[0].decode()


class TestGetFileSize:
    @pytest.mark.parametrize("size", [0, 100, 10 * 1024 * 1024])
    @pytest.mark.parametrize("position", [0, 0.5, 1])
    def test_size(self, size, position):
        file_obj = io.BytesIO(b"a" * size)
        file_obj.seek(int(size * position))

        assert https.get_file_size(file_obj) == size
        assert file_obj.tell() == int(size * position)
