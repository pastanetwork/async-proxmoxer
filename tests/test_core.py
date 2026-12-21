import logging
from enum import Enum

import pytest

from proxmoxer import (
    ConfigurationError,
    ProxmoxAPI,
    ProxmoxResource,
    ResourceException,
    ValidationError,
    core,
)
from proxmoxer.backends import https

from .fake_proxmox import error

BASE_URL = "http://example.com/"


def url(resource):
    return resource._store["base_url"]


class TestPaths:
    resource = ProxmoxResource(base_url=BASE_URL)

    @pytest.mark.parametrize(
        ("base", "args", "expected"),
        [
            ("", [""], "/"),
            ("", ["nodes"], "/nodes"),
            ("https://host:80", [""], "https://host:80/"),
            ("https://host", ["nodes", "node1"], "https://host/nodes/node1"),
            ("https://host/base#a?b=c", ["path"], "https://host/base/path#a?b=c"),
        ],
    )
    def test_url_join(self, base, args, expected):
        assert self.resource.url_join(base, *args) == expected

    def test_repr(self):
        obj = ProxmoxResource(base_url="root")
        assert repr(obj.first.second("third")) == "ProxmoxResource (root/first/second/third)"

    def test_private_attribute(self):
        with pytest.raises(AttributeError, match="_thing"):
            _ = self.resource._thing

    def test_call(self):
        class Stringable:
            def __str__(self):
                return "string"

        assert url(self.resource("nodes")) == BASE_URL + "nodes"
        assert url(self.resource("")) == BASE_URL
        assert url(self.resource(None)) == BASE_URL
        assert url(self.resource(["nodes", "node1"])) == BASE_URL + "nodes/node1"
        assert url(self.resource(0)) == BASE_URL + "0"
        assert url(self.resource("100/status")) == BASE_URL + "100/status"
        assert url(self.resource(b"100/status")) == BASE_URL + "100/status"
        assert url(self.resource(Stringable())) == BASE_URL + "string"

    @pytest.mark.parametrize(
        "segment",
        [
            "..",
            ".",
            "../101",
            "a/../b",
            "%2e%2e",
            "%2E./x",
            "..%2F101",
            "x%2f..%2fy",
            b"..",
            ["a", ".."],
        ],
    )
    def test_dot_segments_are_refused(self, segment):
        with pytest.raises(ValidationError):
            self.resource.nodes("pve").qemu(100).snapshot(segment)
        with pytest.raises(ValidationError):
            self.resource.url_join(BASE_URL, *(segment if isinstance(segment, list) else [segment]))

    def test_names_with_dots_are_accepted(self):
        assert (
            url(
                self.resource(
                    "pve.example.com",
                )
            )
            == BASE_URL + "pve.example.com"
        )
        assert url(self.resource("...")) == BASE_URL + "..."

    async def test_special_characters_stay_in_the_path(self, server, proxmox):
        await proxmox.nodes("n").snapshot("a?x=1#b").config.get()
        await proxmox.storage("local").content("local:iso/my file+1.iso").get()
        await proxmox.storage("local").content("local%3Aiso%2Fa.iso").get()

        paths = [r.path for r in server.received()]
        assert paths[0] == "/nodes/n/snapshot/a%3Fx=1%23b/config"
        assert paths[1] == "/storage/local/content/local:iso/my%20file+1.iso"
        assert paths[2] in (
            "/storage/local/content/local%3Aiso%2Fa.iso",
            "/storage/local/content/local:iso%2Fa.iso",
        )


class TestRequests:
    @pytest.mark.parametrize(
        ("name", "method"),
        [
            ("get", "GET"),
            ("post", "POST"),
            ("put", "PUT"),
            ("delete", "DELETE"),
            ("create", "POST"),
            ("set", "PUT"),
        ],
    )
    async def test_methods(self, server, proxmox, name, method):
        server.on(method, "/nodes/pve", {"key": "value"})

        assert await getattr(proxmox.nodes, name)("pve", param="x") == {"key": "value"}

        (request,) = server.received()
        assert (request.method, request.path) == (method, "/nodes/pve")
        sent = request.query if method in ("GET", "DELETE") else request.form
        assert sent == {"param": ["x"]}

    async def test_values_are_converted(self, server, proxmox):
        class Color(str, Enum):
            RED = "red"

        values = {
            "yes": True,
            "no": False,
            "nothing": None,
            "color": Color.RED,
            "raw": "é".encode(),
            "items": ["a", True, Color.RED],
            "number": 3,
        }
        expected = {
            "yes": ["1"],
            "no": ["0"],
            "color": ["red"],
            "raw": ["é"],
            "items": ["a", "1", "red"],
            "number": ["3"],
        }

        await proxmox.version.get(**values)
        await proxmox.version.post(**values)

        read, write = server.received()
        assert read.query == expected
        assert write.form == expected

    async def test_error(self, server, proxmox):
        server.on(
            "POST",
            "/nodes",
            error(400, "Parameter verification failed.", errors={"vmid": "invalid format"}),
        )

        with pytest.raises(ResourceException) as exc_info:
            await proxmox.nodes.post(vmid="x")

        assert exc_info.value.status_code == 400
        assert exc_info.value.content == "Parameter verification failed."
        assert exc_info.value.errors == {"vmid": "invalid format"}
        assert exc_info.value.exit_code is None
        assert exc_info.value.message == "Bad Request: Parameter verification failed."

    async def test_error_message_is_kept(self, server, proxmox):
        server.on(
            "PUT", "/nodes", error(500, "failed", message="detected modified configuration\n")
        )

        with pytest.raises(ResourceException, match="detected modified configuration"):
            await proxmox.nodes.put()

    async def test_unknown_status(self, server, proxmox):
        server.on("GET", "/nodes", error(595, "No route to host"))

        with pytest.raises(ResourceException, match="Errors during connection establishment"):
            await proxmox.nodes.get()

    async def test_redirect_is_an_error_for_a_write(self, server, proxmox):
        redirect = error(301, "Moved Permanently")
        redirect.headers["Location"] = "/api2/json/elsewhere"
        server.on("POST", "/nodes", redirect)

        with pytest.raises(ResourceException) as exc_info:
            await proxmox.nodes.post()

        assert exc_info.value.status_code == 301
        assert len(server.received()) == 1

    async def test_secrets_are_not_logged(self, server, connect, caplog):
        caplog.set_level(logging.DEBUG, logger="proxmoxer")
        server.on(
            "POST",
            "/access/ticket",
            {"ticket": "secret-ticket", "CSRFPreventionToken": "secret-csrf"},
        )
        server.on("POST", "/access/users/a@pve/token/b", {"value": "secret-value"})
        api = await connect(user="root@pam", password="secret-password")

        await api.access.users("a@pve").token("b").post(password="secret-param")

        assert "POST" in caplog.text
        assert "password" in caplog.text
        assert "secret" not in caplog.text


class TestProxmoxAPI:
    async def test_create(self):
        async with await ProxmoxAPI.create(
            "host", token_name="name", token_value="value", service="pVe", backend="hTtPs"
        ) as api:
            assert isinstance(api, core.ProxmoxResource)
            assert isinstance(api._backend, https.Backend)
            assert api._backend.auth.service == "PVE"
            assert repr(api) == "ProxmoxAPI (https backend for https://host:8006/api2/json)"

    @pytest.mark.parametrize(
        ("options", "message"),
        [
            ({"host": "host", "service": "NA"}, "NA service is not supported"),
            (
                {"host": "host", "service": "pbs", "backend": "LocaL"},
                "PBS service does not support local backend",
            ),
            (
                {"host": "host", "backend": "local"},
                "local backend does not support host keyword",
            ),
            ({"host": "host"}, "No valid authentication credentials were supplied"),
        ],
    )
    async def test_invalid_configuration(self, options, message):
        with pytest.raises(ConfigurationError) as exc_info:
            await ProxmoxAPI.create(**options)
        assert exc_info.value.message == message

    async def test_local(self):
        api = await ProxmoxAPI.create(backend="local")
        assert repr(api) == "ProxmoxAPI (local backend for localhost)"
        assert await api.get_tokens() == (None, None)
        await api.close()

    @pytest.mark.parametrize(
        ("service", "port"), [("PVE", 8006), ("PMG", 8006), ("PBS", 8007), ("PDM", 8443)]
    )
    def test_default_port(self, service, port):
        backend = https.Backend("host", password="x", service=service)
        assert backend.get_base_url() == f"https://host:{port}/api2/json"
