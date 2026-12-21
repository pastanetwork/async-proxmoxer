"""Tests of the SSH backend against a real SSH server, on this machine."""

import asyncio
import io
import json
import shlex

import asyncssh
import pytest

from proxmoxer import AuthenticationError, ProxmoxAPI, ResourceException
from proxmoxer import ConnectionError as ProxmoxConnectionError
from proxmoxer.backends import ssh
from proxmoxer.exceptions import SSHError
from proxmoxer.retry import RetryStrategy


class FakeHost:
    """SSH server that answers in place of pvesh."""

    def __init__(self, root):
        self.root = root
        self.host_key = asyncssh.generate_private_key("ssh-ed25519")
        self.user_key = asyncssh.generate_private_key("ssh-ed25519")
        self.commands = []
        self.connections = []
        self.logins = 0
        self.answer = ("null", "", 0)
        self.delay = 0
        self.drop = 0
        self.port = 0

    async def start(self):
        host = self

        class Server(asyncssh.SSHServer):
            def connection_made(self, conn):
                host.connections.append(conn)

            def begin_auth(self, username):
                return True

            def password_auth_supported(self):
                return True

            def validate_password(self, username, password):
                host.logins += 1
                return (username, password) == ("root", "secret")

            def public_key_auth_supported(self):
                return True

            def validate_public_key(self, username, key):
                return key.public_data == host.user_key.public_data

        self.server = await asyncssh.create_server(
            Server,
            "127.0.0.1",
            0,
            server_host_keys=[self.host_key],
            process_factory=self.handle,
            sftp_factory=lambda chan: asyncssh.SFTPServer(chan, chroot=str(self.root)),
        )
        self.port = self.server.sockets[0].getsockname()[1]

    async def handle(self, process):
        self.commands.append(shlex.split(process.command))
        if self.drop:
            self.drop -= 1
            process.get_extra_info("connection").abort()
            return
        await asyncio.sleep(self.delay)
        stdout, stderr, exit_code = self.answer
        process.stdout.write(stdout)
        process.stderr.write(stderr)
        process.exit(exit_code)

    async def stop(self):
        self.server.close()
        for conn in self.connections:
            conn.abort()
        await self.server.wait_closed()


@pytest.fixture
async def host(tmp_path):
    (tmp_path / "root/var/tmp").mkdir(parents=True)
    fake = FakeHost(tmp_path / "root")
    await fake.start()
    yield fake
    await fake.stop()


@pytest.fixture
async def connect(host, tmp_path, monkeypatch):
    monkeypatch.setattr(ssh, "RETRY_STRATEGY", RetryStrategy(max_attempts=3, initial_delay=0))
    known_hosts = tmp_path / "known_hosts"
    public_key = host.host_key.export_public_key().decode()
    known_hosts.write_text(f"[127.0.0.1]:{host.port} {public_key}")
    opened = []

    async def _connect(**options):
        options = {"password": "secret", "known_hosts": known_hosts, "timeout": 5, **options}
        api = await ProxmoxAPI.create("127.0.0.1", port=host.port, backend="ssh", **options)
        opened.append(api)
        return api

    yield _connect
    for api in opened:
        await api.close()


class TestCommands:
    async def test_request(self, host, connect):
        api = await connect()
        host.answer = (json.dumps([{"node": "é"}]), "", 0)

        assert await api.nodes.get() == [{"node": "é"}]
        assert host.commands == [["pvesh", "get", "/nodes", "--output-format", "json"]]
        assert repr(api) == f"ProxmoxAPI (ssh backend for root@127.0.0.1:{host.port})"

    async def test_values_are_quoted(self, host, connect):
        api = await connect()
        text = "hello; reboot # $(id) `id` 'a' \"b\"\nline"
        await api.nodes("n").qemu(1).config.put(description=text)
        assert host.commands[0][3:5] == ["-description", text]

    async def test_error(self, host, connect):
        api = await connect()
        host.answer = ("", "403 Permission check failed\n", 255)
        with pytest.raises(ResourceException, match="Permission check failed") as exc_info:
            await api.nodes.get()
        assert (exc_info.value.status_code, exc_info.value.exit_code) == (403, 255)
        assert len(host.commands) == 1

    async def test_connection_is_reused(self, host, connect):
        api = await connect()
        for _ in range(12):
            await api.nodes.get()
        assert len(host.connections) == 1

        await asyncio.gather(*(api.nodes.get() for _ in range(25)))
        assert len(host.connections) <= 10

    async def test_errors_do_not_block_the_next_requests(self, host, connect):
        api = await connect(timeout=1)
        host.delay = 3
        errors = await asyncio.gather(
            *(api.nodes.post() for _ in range(12)), return_exceptions=True
        )
        assert all("may still be running" in str(e) for e in errors), errors
        host.delay = 0
        assert await asyncio.wait_for(api.nodes.get(), 5) is None

    async def test_close(self, host, connect):
        api = await connect()
        await api.nodes.get()
        await api.close()
        await asyncio.wait_for(host.connections[0].wait_closed(), 5)


class TestRetries:
    async def test_read(self, host, connect):
        api = await connect()
        host.drop = 2
        assert await api.nodes.get() is None
        assert len(host.commands) == 3

    @pytest.mark.parametrize("method", ["post", "put", "delete"])
    async def test_write_is_sent_once(self, host, connect, method):
        api = await connect()
        host.drop = 1
        with pytest.raises(SSHError):
            await getattr(api.nodes, method)()
        assert len(host.commands) == 1

    async def test_write_after_a_closed_connection(self, host, connect):
        api = await connect()
        await api.nodes.get()
        host.connections[0].abort()
        await asyncio.sleep(0.1)
        assert await api.nodes.post() is None
        assert len(host.commands) == 2


class TestConnection:
    async def test_wrong_password(self, host, connect):
        api = await connect(password="wrong")
        with pytest.raises(AuthenticationError):
            await api.nodes.get()
        # Trying again could lock the account
        assert host.logins == 1

    async def test_key(self, host, connect, tmp_path):
        key = tmp_path / "key"
        key.write_bytes(host.user_key.export_private_key("pkcs8-pem", passphrase="phrase"))
        api = await connect(password=None, private_key=str(key), passphrase="phrase")
        assert await api.nodes.get() is None

    async def test_unknown_host_is_refused(self, host, connect, tmp_path):
        empty = tmp_path / "empty"
        empty.write_text("")
        api = await connect(known_hosts=empty)
        with pytest.raises(SSHError, match="known_hosts"):
            await api.nodes.get()
        assert host.logins == 0

        api = await connect(known_hosts=empty, verify_host_key=False)
        assert await api.nodes.get() is None

    async def test_no_server(self, host, connect):
        api = await connect()
        await host.stop()
        with pytest.raises(ProxmoxConnectionError):
            await api.nodes.get()


class TestUpload:
    async def test_upload(self, host, connect):
        api = await connect()
        content = bytes(range(256)) * 10_000
        await (
            api.nodes("n")
            .storage("local")
            .upload.post(content="iso", filename=("my file.iso", io.BytesIO(content)))
        )

        (command,) = host.commands
        assert command[command.index("-filename") + 1] == "my file.iso"
        path = command[command.index("-tmpfilename") + 1]
        assert (host.root / path.lstrip("/")).read_bytes() == content

    async def test_failure_removes_the_file(self, host, connect):
        api = await connect()
        host.answer = ("", "500 failed", 255)
        with pytest.raises(ResourceException):
            await api.upload.post(filename=("a.iso", io.BytesIO(b"x")))
        assert host.commands[1][:2] == ["rm", "-f"]
