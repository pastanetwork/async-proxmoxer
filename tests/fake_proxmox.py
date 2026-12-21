"""
Local HTTPS server that stands in for Proxmox in the tests.

It records what it really receives, so the tests check what goes over the network
instead of the calls made to a mocked library.
"""

from __future__ import annotations

import asyncio
import datetime
import ipaddress
import json
import ssl
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs

from aiohttp import web
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID


def create_certificate(path: Path) -> Path:
    """Create a self-signed certificate for 127.0.0.1, with its key in the same file."""
    key = ec.generate_private_key(ec.SECP256R1())
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "fake-proxmox")])
    now = datetime.datetime.now(datetime.timezone.utc)
    cert = (
        x509.CertificateBuilder()
        .subject_name(name)
        .issuer_name(name)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - datetime.timedelta(days=1))
        .not_valid_after(now + datetime.timedelta(days=1))
        .add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True)
        .add_extension(
            x509.SubjectAlternativeName([x509.IPAddress(ipaddress.ip_address("127.0.0.1"))]),
            critical=False,
        )
        .sign(key, hashes.SHA256())
    )
    path.write_bytes(
        key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
        + cert.public_bytes(serialization.Encoding.PEM)
    )
    return path


@dataclass
class Received:
    """Request received by the server."""

    method: str
    path: str
    headers: dict[str, str]
    body: bytes
    client_port: int
    query: dict[str, list[str]] = field(default_factory=dict)

    @property
    def form(self) -> dict[str, list[str]]:
        """Decoded body of a form."""
        return parse_qs(self.body.decode(), keep_blank_values=True)


DROP = object()
"""Answer that closes the connection, once the request is read, without a response."""


class FakeProxmox:
    """Records the requests and answers with what the test registered."""

    def __init__(self, certificate: Path) -> None:
        self.certificate = certificate
        self.requests: list[Received] = []
        self.port = 0
        self._answers: dict[tuple[str, str], list[Any]] = {}
        self._runner: web.AppRunner | None = None

    def on(self, method: str, path: str, *answers: Any) -> None:
        """
        Register the answers to a request, the last one being repeated.

        An answer is the data to return, a web.Response, DROP, an exception-free
        number of seconds to wait before answering, or a function of the request.
        """
        self._answers[method, path] = list(answers)

    def received(self, method: str | None = None) -> list[Received]:
        """Requests received, without the logins."""
        return [
            r
            for r in self.requests
            if not r.path.endswith("/access/ticket") and method in (None, r.method)
        ]

    @property
    def logins(self) -> list[dict[str, str]]:
        """Credentials received."""
        return [
            {k: v[0] for k, v in r.form.items()}
            for r in self.requests
            if r.path.endswith("/access/ticket")
        ]

    async def _handle(self, request: web.Request) -> web.StreamResponse:
        path = request.raw_path.split("?")[0].removeprefix("/api2/json")
        received = Received(
            request.method,
            path,
            dict(request.headers),
            await request.read(),
            request.transport.get_extra_info("peername")[1],
            {k: request.query.getall(k) for k in request.query},
        )
        self.requests.append(received)

        answers = self._answers.get((request.method, path), [None])
        answer = answers.pop(0) if len(answers) > 1 else answers[0]

        if isinstance(answer, Callable):
            answer = answer(received)
        if isinstance(answer, float):
            await asyncio.sleep(answer)
            answer = None
        if answer is DROP:
            request.transport.abort()
            return web.Response()
        if isinstance(answer, web.Response):
            # A response object can only be sent once
            copy = web.Response(
                status=answer.status, reason=answer.reason, body=answer.body, headers=answer.headers
            )
            copy.cookies.update(answer.cookies)
            return copy
        return web.json_response({"data": answer})

    async def start(self, *, require_client_cert: bool = False) -> None:
        """Start listening on a free port."""
        context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
        context.load_cert_chain(self.certificate)
        if require_client_cert:
            context.load_verify_locations(self.certificate)
            context.verify_mode = ssl.CERT_REQUIRED

        app = web.Application(client_max_size=64 * 1024 * 1024)
        app.router.add_route("*", "/{path:.*}", self._handle)
        self._runner = web.AppRunner(app, shutdown_timeout=0.1)
        await self._runner.setup()
        site = web.TCPSite(self._runner, "127.0.0.1", 0, ssl_context=context)
        await site.start()
        self.port = site._server.sockets[0].getsockname()[1]

    async def stop(self) -> None:
        """Stop the server."""
        if self._runner:
            await self._runner.cleanup()


def error(status: int, reason: str, **body: Any) -> web.Response:
    """Build an error answer, with the reason in the status line as Proxmox does."""
    return web.Response(
        status=status,
        reason=reason,
        body=json.dumps({"data": None, **body}).encode(),
        content_type="application/json",
    )
