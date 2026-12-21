"""SSH backend, which runs pvesh on the host."""

import os

import pytest

from proxmoxer import ProxmoxAPI, ResourceException
from proxmoxer.helpers import ClusterFirewallManager

from .conftest import HOST

SSH_KEY = os.environ.get("PROXMOX_TEST_SSH_KEY")

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(not SSH_KEY, reason="PROXMOX_TEST_SSH_KEY is not set"),
]


@pytest.fixture
async def ssh():
    """ProxmoxAPI connected as root with SSH."""
    host = HOST.rsplit(":", 1)[0] if HOST.count(":") == 1 else HOST
    options = {"port": int(os.environ.get("PROXMOX_TEST_SSH_PORT", "22")), "private_key": SSH_KEY}
    if known_hosts := os.environ.get("PROXMOX_TEST_SSH_KNOWN_HOSTS"):
        options["known_hosts"] = known_hosts
    async with await ProxmoxAPI.create(host, backend="ssh", user="root", **options) as api:
        yield api


async def test_read(ssh, api):
    assert await ssh.version.get() == await api.version.get()
    assert [n["node"] for n in await ssh.nodes.get()] == [n["node"] for n in await api.nodes.get()]


async def test_values_are_not_run_by_the_shell(ssh, name):
    comment = 'it\'s "quoted" $(id) `id` ; echo $HOME | cat > /tmp/ci && \\ end'
    firewall = ClusterFirewallManager(ssh)

    await firewall.add_alias(name, "192.0.2.1", comment=comment)
    try:
        assert (await firewall.get_alias(name)).comment == comment
    finally:
        await firewall.delete_alias(name)


async def test_missing_resource(ssh, vm):
    with pytest.raises(ResourceException, match="does not exist") as exc_info:
        await ssh.nodes(vm.node).qemu(999_999_999).config.get()

    assert exc_info.value.exit_code
