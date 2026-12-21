"""Fixtures shared by all the tests."""

import pytest

from proxmoxer import ProxmoxAPI
from proxmoxer.backends import https
from proxmoxer.retry import RetryStrategy

from .fake_proxmox import FakeProxmox, create_certificate


@pytest.fixture(scope="session")
def certificate(tmp_path_factory):
    """Self-signed certificate of the fake server."""
    return create_certificate(tmp_path_factory.mktemp("tls") / "server.pem")


@pytest.fixture
async def server(certificate):
    """Fake Proxmox server."""
    fake = FakeProxmox(certificate)
    await fake.start()
    yield fake
    await fake.stop()


@pytest.fixture
async def connect(server, monkeypatch):
    """Function that opens a ProxmoxAPI connected to the fake server."""
    monkeypatch.setattr(https, "RETRY_STRATEGY", RetryStrategy(max_attempts=3, initial_delay=0))
    opened = []

    async def _connect(**options):
        if not {"password", "token_name"} & options.keys():
            options = {"full_token_id": "root@pam!test", "token_value": "secret-token", **options}
        options.setdefault("verify_ssl", str(server.certificate))
        api = await ProxmoxAPI.create(f"127.0.0.1:{server.port}", **options)
        opened.append(api)
        return api

    yield _connect

    for api in opened:
        await api.close()


@pytest.fixture
async def proxmox(connect):
    """ProxmoxAPI connected to the fake server with an API token."""
    return await connect()
