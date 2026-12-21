"""Every read method of the helpers, on a fresh Proxmox: they must understand its answers."""

import inspect

import pytest

from proxmoxer import ResourceException, helpers

pytestmark = pytest.mark.integration

# How to build each manager, with the test VM for those that need a node or a guest
MANAGERS = {
    "AccessManager": lambda api, vm: helpers.AccessManager(api),
    "ClusterFirewallManager": lambda api, vm: helpers.ClusterFirewallManager(api),
    "ClusterManager": lambda api, vm: helpers.ClusterManager(api),
    "DiskManager": lambda api, vm: helpers.DiskManager(api, vm.node),
    "FirewallManager": lambda api, vm: helpers.FirewallManager(api, vm.node, vm.vmid),
    "NodeFirewallManager": lambda api, vm: helpers.NodeFirewallManager(api, vm.node),
    "NodeManager": lambda api, vm: helpers.NodeManager(api, vm.node),
    "NotificationManager": lambda api, vm: helpers.NotificationManager(api),
    "PoolManager": lambda api, vm: helpers.PoolManager(api),
    "SDNManager": lambda api, vm: helpers.SDNManager(api),
    "StorageManager": lambda api, vm: helpers.StorageManager(api),
}

# Managers that are not read here, and why
NOT_READ = {
    "CephManager": "Ceph is not installed",
    "SecurityGroupManager": "needs a group, see test_firewall",
}

# Methods that are not called, and why
SKIPPED = {
    ("ClusterManager", "get_acme_tos"): "asks an ACME server on the Internet",
}

# Errors that Proxmox can give instead of an answer, depending on the host
REFUSALS = {
    # Proxmox VE 9 replaced the HA groups with HA rules
    ("ClusterManager", "list_ha_groups"): "ha groups have been migrated to rules",
    ("DiskManager", "list_zfs"): "zfsutils-linux not installed",
}


def reads(cls):
    """Names of the read methods that need no argument."""
    for name, method in inspect.getmembers(cls, inspect.iscoroutinefunction):
        parameters = list(inspect.signature(method).parameters.values())[1:]
        if name.startswith(("get_", "list_")) and all(
            p.default is not p.empty or p.kind in (p.VAR_POSITIONAL, p.VAR_KEYWORD)
            for p in parameters
        ):
            yield name


READS = [
    pytest.param(manager, method, id=f"{manager}.{method}")
    for manager in MANAGERS
    for method in reads(getattr(helpers, manager))
]


def test_every_manager_is_read():
    managers = {name for name in helpers.__all__ if name.endswith("Manager")}
    assert managers == MANAGERS.keys() | NOT_READ.keys()


@pytest.mark.parametrize(("manager", "method"), READS)
async def test_read(api, vm, manager, method):
    if reason := SKIPPED.get((manager, method)):
        pytest.skip(reason)

    try:
        result = await getattr(MANAGERS[manager](api, vm), method)()
    except ResourceException as error:
        refusal = REFUSALS.get((manager, method))
        if refusal is None or refusal not in error.message:
            raise
        return

    if method.startswith("list_"):
        assert isinstance(result, list)
