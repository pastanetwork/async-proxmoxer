"""
Backends that run pvesh: SSH from here, and local on the Proxmox host itself.

The local tests only run on the host, with PROXMOX_TEST_LOCAL=1: the CI copies the tests
into the container to run them there.
"""

import os

import pytest
import pytest_asyncio

from proxmoxer import ProxmoxAPI, ResourceException
from proxmoxer.helpers import ClusterFirewallManager

from .conftest import HOST

pytestmark = pytest.mark.integration


async def open_ssh():
    if not (key := os.environ.get("PROXMOX_TEST_SSH_KEY")):
        pytest.skip("PROXMOX_TEST_SSH_KEY is not set")
    options = {"port": int(os.environ.get("PROXMOX_TEST_SSH_PORT", "22")), "private_key": key}
    if known_hosts := os.environ.get("PROXMOX_TEST_SSH_KNOWN_HOSTS"):
        options["known_hosts"] = known_hosts
    host = HOST.rsplit(":", 1)[0] if HOST.count(":") == 1 else HOST
    return await ProxmoxAPI.create(host, backend="ssh", user="root", **options)


async def open_local():
    if not os.environ.get("PROXMOX_TEST_LOCAL"):
        pytest.skip("Only on the Proxmox host, with PROXMOX_TEST_LOCAL=1")
    return await ProxmoxAPI.create(backend="local")


@pytest_asyncio.fixture(loop_scope="session", params=["ssh", "local"])
async def backend(request):
    """ProxmoxAPI with a backend that runs pvesh."""
    opened = await (open_ssh() if request.param == "ssh" else open_local())
    async with opened:
        yield opened


async def test_read(backend, api):
    assert await backend.version.get() == await api.version.get()
    assert [n["node"] for n in await backend.nodes.get()] == [
        n["node"] for n in await api.nodes.get()
    ]


async def test_values_are_not_run_by_the_shell(backend, name):
    comment = 'it\'s "quoted" $(id) `id` ; echo $HOME | cat > /tmp/ci && \\ end'
    firewall = ClusterFirewallManager(backend)

    await firewall.add_alias(name, "192.0.2.1", comment=comment)
    try:
        assert (await firewall.get_alias(name)).comment == comment
    finally:
        await firewall.delete_alias(name)


async def test_missing_resource(backend):
    node = (await backend.nodes.get())[0]["node"]

    with pytest.raises(ResourceException, match="does not exist") as exc_info:
        await backend.nodes(node).qemu(999_999_999).config.get()

    assert exc_info.value.exit_code
