"""Firewall helpers: rules, options, aliases, IP sets and security groups."""

import pytest
import pytest_asyncio

from proxmoxer import ResourceException
from proxmoxer.helpers import (
    ClusterFirewallManager,
    FirewallManager,
    FirewallRule,
    NodeFirewallManager,
)

pytestmark = pytest.mark.integration

# Addresses and networks of an IP set, IPv4 and IPv6
CIDRS = ["192.0.2.0/24", "198.51.100.7", "2001:db8::/64", "2001:db8:1::5"]


@pytest_asyncio.fixture(loop_scope="session")
async def vm_firewall(api, vm):
    """Firewall of the test VM, left without rules and disabled."""
    firewall = FirewallManager(api, vm.node, vm.vmid)
    yield firewall
    for _ in await firewall.get_rules():
        await firewall.delete_rule(0)
    await firewall.disable()


@pytest.fixture(params=["vm", "cluster"])
def objects(request, api, vm):
    """Firewall that holds aliases and IP sets: the one of the VM, or the cluster's."""
    if request.param == "vm":
        return FirewallManager(api, vm.node, vm.vmid)
    return ClusterFirewallManager(api)


async def test_rules(vm_firewall):
    await vm_firewall.add_rule(FirewallRule("ACCEPT", "in", proto="tcp", dport=22, comment="ssh"))
    # A new rule goes first
    await vm_firewall.allow_https(source="192.0.2.0/24")

    rules = await vm_firewall.get_rules()
    assert [(r.pos, r.proto, str(r.dport), r.comment) for r in rules] == [
        (0, "tcp", "443", "Allow HTTPS"),
        (1, "tcp", "22", "ssh"),
    ]
    assert rules[0].source == "192.0.2.0/24"

    await vm_firewall.move_rule(1, 0)
    await vm_firewall.update_rule(0, FirewallRule("DROP", "in", proto="tcp", dport=22))
    rule = await vm_firewall.get_rule(0)
    assert (rule.action, str(rule.dport), rule.comment) == ("DROP", "22", "ssh")

    await vm_firewall.update_rule(0, FirewallRule("DROP", "in"), delete=["comment"])
    assert (await vm_firewall.get_rule(0)).comment is None


async def test_digest_of_a_changed_list_is_refused(vm_firewall):
    await vm_firewall.allow_ssh()
    digest = (await vm_firewall.get_rules())[0].digest
    await vm_firewall.allow_http()

    with pytest.raises(ResourceException, match="detected modified configuration"):
        await vm_firewall.delete_rule(0, digest=digest)

    assert len(await vm_firewall.get_rules()) == 2


async def test_options(vm_firewall):
    await vm_firewall.enable()
    assert (await vm_firewall.get_options()).enable

    await vm_firewall.set_options(policy_in="DROP", log_level_in="info")
    options = await vm_firewall.get_options()
    assert (options.policy_in, options.log_level_in) == ("DROP", "info")

    await vm_firewall.disable()
    assert not (await vm_firewall.get_options()).enable


async def test_alias(objects, name):
    await objects.add_alias(name, "192.0.2.1", comment="first")
    try:
        alias = await objects.get_alias(name)
        assert (alias.cidr, alias.comment) == ("192.0.2.1", "first")

        await objects.update_alias(name, "2001:db8::1", comment="second", digest=alias.digest)
        alias = await objects.get_alias(name)
        assert (alias.cidr, alias.comment) == ("2001:db8::1", "second")
        assert name in [ref.name for ref in await objects.get_refs("alias")]
    finally:
        await objects.delete_alias(name)

    assert name not in [alias.name for alias in await objects.get_aliases()]


async def test_ipset(objects, name):
    await objects.create_ipset(name, comment="ci")
    try:
        for cidr in CIDRS:
            await objects.add_ipset_entry(name, cidr, comment=cidr)
        await objects.add_ipset_entry(name, "192.0.2.128/25", nomatch=True)

        entries = {entry.cidr: entry for entry in await objects.get_ipset_entries(name)}
        assert set(entries) == {*CIDRS, "192.0.2.128/25"}
        assert entries["192.0.2.128/25"].nomatch
        assert entries["2001:db8::/64"].comment == "2001:db8::/64"
        assert name in [ref.name for ref in await objects.get_refs("ipset")]

        await objects.update_ipset_entry(name, "2001:db8::/64", comment="changed")
        entries = {entry.cidr: entry for entry in await objects.get_ipset_entries(name)}
        assert entries["2001:db8::/64"].comment == "changed"

        for cidr in entries:
            await objects.delete_ipset_entry(name, cidr)
        assert await objects.get_ipset_entries(name) == []
    finally:
        await objects.delete_ipset(name, force=True)

    assert name not in [ipset.name for ipset in await objects.get_ipsets()]


async def test_missing_ipset(objects, name):
    with pytest.raises(ResourceException, match="no such IPSet"):
        await objects.get_ipset_entries(name)


async def test_security_group(api, vm, vm_firewall, name):
    cluster = ClusterFirewallManager(api)
    await cluster.create_group(name, comment="ci")
    group = cluster.group(name)
    try:
        await group.allow_ssh()
        await group.allow_https()
        assert [str(rule.dport) for rule in await group.get_rules()] == ["443", "22"]

        await vm_firewall.add_rule(FirewallRule(name, "group"))
        rule = (await vm_firewall.get_rules())[0]
        assert (rule.type, rule.action) == ("group", name)

        with pytest.raises(ResourceException, match="is not empty"):
            await cluster.delete_group(name)
    finally:
        for _ in await group.get_rules():
            await group.delete_rule(0)
        await vm_firewall.delete_rule(0)
        await cluster.delete_group(name)

    assert name not in [group.name for group in await cluster.get_groups()]


async def test_read_only(api, vm):
    """The firewalls of the node and of the cluster, read without a change."""
    node = NodeFirewallManager(api, vm.node)
    cluster = ClusterFirewallManager(api)

    assert isinstance(await node.get_rules(), list)
    await node.get_options()
    await cluster.get_options()
    assert "SSH" in [macro.name for macro in await cluster.get_macros()]
