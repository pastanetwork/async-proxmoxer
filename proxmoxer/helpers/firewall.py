"""
Firewall helpers for Proxmoxer.

Provides high-level async API for managing the firewall of the VMs and containers, of
the nodes and of the cluster, with full type safety.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, fields
from typing import Any, Literal

from ..types import ResponseData
from ._utils import StrEnum

logger = logging.getLogger(__name__)


class FirewallRuleAction(StrEnum):
    """Firewall rule action."""

    ACCEPT = "ACCEPT"
    REJECT = "REJECT"
    DROP = "DROP"


class FirewallRuleType(StrEnum):
    """Firewall rule direction type."""

    IN = "in"
    OUT = "out"
    FORWARD = "forward"
    GROUP = "group"


class FirewallLogLevel(StrEnum):
    """Firewall log level."""

    EMERG = "emerg"
    ALERT = "alert"
    CRIT = "crit"
    ERR = "err"
    WARNING = "warning"
    NOTICE = "notice"
    INFO = "info"
    DEBUG = "debug"
    NOLOG = "nolog"


class FirewallProtocol(StrEnum):
    """Network protocols."""

    TCP = "tcp"
    UDP = "udp"
    ICMP = "icmp"
    ICMPV6 = "icmpv6"
    AH = "ah"
    ESP = "esp"
    GRE = "gre"
    IPIP = "ipip"
    ALL = "all"


@dataclass
class FirewallOptions:
    """Firewall options configuration."""

    enable: bool = False
    dhcp: bool = False
    ipfilter: bool = False
    log_level_in: str | None = None
    log_level_out: str | None = None
    macfilter: bool = False
    ndp: bool = False
    policy_in: str = "DROP"
    policy_out: str = "ACCEPT"
    radv: bool = False

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FirewallOptions:
        """Create FirewallOptions from API response."""
        return cls(
            enable=bool(data.get("enable", 0)),
            dhcp=bool(data.get("dhcp", 0)),
            ipfilter=bool(data.get("ipfilter", 0)),
            log_level_in=data.get("log_level_in"),
            log_level_out=data.get("log_level_out"),
            macfilter=bool(data.get("macfilter", 0)),
            ndp=bool(data.get("ndp", 0)),
            policy_in=data.get("policy_in", "DROP"),
            policy_out=data.get("policy_out", "ACCEPT"),
            radv=bool(data.get("radv", 0)),
        )


@dataclass
class ClusterFirewallOptions:
    """Firewall options of the cluster. None means that the option is not set."""

    enable: bool = False
    ebtables: bool = True
    log_ratelimit: str | None = None
    policy_in: str | None = None
    policy_out: str | None = None
    policy_forward: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ClusterFirewallOptions:
        """Create ClusterFirewallOptions from API response."""
        return cls(
            enable=bool(data.get("enable", 0)),
            ebtables=bool(data.get("ebtables", 1)),
            log_ratelimit=data.get("log_ratelimit"),
            policy_in=data.get("policy_in"),
            policy_out=data.get("policy_out"),
            policy_forward=data.get("policy_forward"),
        )


@dataclass
class NodeFirewallOptions:
    """Firewall options of a node. None means that the option is not set."""

    enable: bool = True
    log_level_in: str | None = None
    log_level_out: str | None = None
    log_level_forward: str | None = None
    log_nf_conntrack: bool = False
    ndp: bool = True
    nf_conntrack_allow_invalid: bool = False
    nf_conntrack_helpers: str | None = None
    nf_conntrack_max: int | None = None
    nf_conntrack_tcp_timeout_established: int | None = None
    nf_conntrack_tcp_timeout_syn_recv: int | None = None
    nftables: bool = False
    nosmurfs: bool | None = None
    protection_synflood: bool = False
    protection_synflood_burst: int | None = None
    protection_synflood_rate: int | None = None
    smurf_log_level: str | None = None
    tcp_flags_log_level: str | None = None
    tcpflags: bool = False

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> NodeFirewallOptions:
        """Create NodeFirewallOptions from API response."""
        options: dict[str, Any] = {}
        for field in fields(cls):
            if field.name in data:
                value = data[field.name]
                # Proxmox writes booleans as 0 or 1
                options[field.name] = bool(value) if "bool" in str(field.type) else value
        return cls(**options)


@dataclass
class FirewallMacro:
    """Predefined rule for a service."""

    name: str
    description: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FirewallMacro:
        """Create FirewallMacro from API response."""
        return cls(name=data["macro"], description=data["descr"])


@dataclass
class FirewallGroup:
    """Security group of the cluster."""

    name: str
    comment: str | None = None
    digest: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FirewallGroup:
        """Create FirewallGroup from API response."""
        return cls(name=data["group"], comment=data.get("comment"), digest=data.get("digest"))


@dataclass
class FirewallAlias:
    """Firewall IP alias."""

    name: str
    cidr: str
    comment: str | None = None
    digest: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FirewallAlias:
        """Create FirewallAlias from API response."""
        return cls(
            name=data["name"],
            cidr=data["cidr"],
            comment=data.get("comment"),
            digest=data.get("digest"),
        )


@dataclass
class FirewallIPSetEntry:
    """IP set entry."""

    cidr: str
    nomatch: bool = False
    comment: str | None = None
    digest: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FirewallIPSetEntry:
        """Create FirewallIPSetEntry from API response."""
        return cls(
            cidr=data["cidr"],
            nomatch=bool(data.get("nomatch", 0)),
            comment=data.get("comment"),
            digest=data.get("digest"),
        )


@dataclass
class FirewallIPSet:
    """IP set configuration."""

    name: str
    comment: str | None = None
    digest: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FirewallIPSet:
        """Create FirewallIPSet from API response."""
        return cls(
            name=data["name"],
            comment=data.get("comment"),
            digest=data.get("digest"),
        )


@dataclass
class FirewallRef:
    """Firewall reference (alias or ipset)."""

    name: str
    type: str  # "alias" or "ipset"
    ref: str
    scope: str
    comment: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FirewallRef:
        """Create FirewallRef from API response."""
        return cls(
            name=data["name"],
            type=data["type"],
            ref=data["ref"],
            scope=data["scope"],
            comment=data.get("comment"),
        )


@dataclass
class FirewallLogEntry:
    """Firewall log entry."""

    n: int  # Line number
    t: str  # Line text

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FirewallLogEntry:
        """Create FirewallLogEntry from API response."""
        return cls(
            n=data["n"],
            t=data["t"],
        )


class FirewallRule:
    """
    Represents a Proxmox firewall rule with type safety.

    Provides a convenient interface for creating and managing firewall rules.
    """

    def __init__(
        self,
        action: FirewallRuleAction | str,
        type: FirewallRuleType | str,
        *,
        enable: bool = True,
        comment: str | None = None,
        dest: str | None = None,
        dport: str | int | None = None,
        icmp_type: str | None = None,
        iface: str | None = None,
        ipversion: int | None = None,
        log: FirewallLogLevel | str | None = None,
        macro: str | None = None,
        pos: int | None = None,
        proto: FirewallProtocol | str | None = None,
        source: str | None = None,
        sport: str | int | None = None,
        digest: str | None = None,
    ) -> None:
        """
        Initialize firewall rule.

        Args:
            action: Rule action (ACCEPT, REJECT, DROP) or name of a security group
            type: Rule type (in, out, forward, group)
            enable: Enable rule (default: True)
            comment: Rule comment/description
            dest: Destination IP/CIDR
            dport: Destination port or port range
            icmp_type: ICMP type specification
            iface: Network interface name
            ipversion: IP version (4 or 6, read-only, found by Proxmox)
            log: Log level
            macro: Use predefined macro
            pos: Rule position (read-only, set by API)
            proto: Protocol (tcp, udp, icmp, etc.)
            source: Source IP/CIDR
            sport: Source port or port range
            digest: Version of the list of rules that this one was read from (read-only)
        """
        self.action = action
        self.type = type
        self.enable = 1 if enable else 0
        self.comment = comment
        self.dest = dest
        self.dport = str(dport) if dport is not None else None
        self.icmp_type = icmp_type
        self.iface = iface
        self.ipversion = ipversion
        self.log = log
        self.macro = macro
        self.pos = pos
        self.proto = proto
        self.source = source
        self.sport = str(sport) if sport is not None else None
        self.digest = digest

    def to_dict(self) -> dict[str, Any]:
        """
        Convert rule to dictionary for API.

        Returns:
            Dictionary representation, without the read-only fields
        """
        data: dict[str, Any] = {
            "action": str(self.action),
            "type": str(self.type),
            "enable": self.enable,
        }
        optional = {
            "comment": self.comment,
            "dest": self.dest,
            "dport": self.dport,
            "icmp-type": self.icmp_type,
            "iface": self.iface,
            "log": self.log,
            "macro": self.macro,
            "proto": self.proto,
            "source": self.source,
            "sport": self.sport,
        }
        return data | {key: str(value) for key, value in optional.items() if value}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FirewallRule:
        """
        Create rule from API response.

        Args:
            data: API response data

        Returns:
            FirewallRule instance
        """
        return cls(
            action=data["action"],
            type=data["type"],
            enable=bool(data.get("enable", 1)),
            comment=data.get("comment"),
            dest=data.get("dest"),
            dport=data.get("dport"),
            icmp_type=data.get("icmp-type"),
            iface=data.get("iface"),
            ipversion=data.get("ipversion"),
            log=data.get("log"),
            macro=data.get("macro"),
            pos=data.get("pos"),
            proto=data.get("proto"),
            source=data.get("source"),
            sport=data.get("sport"),
            digest=data.get("digest"),
        )

    def __repr__(self) -> str:
        """String representation."""
        parts = [str(self.type).upper(), str(self.action)]

        if self.proto:
            parts.append(str(self.proto).upper())

        if self.source:
            parts.append(f"from {self.source}")

        if self.sport:
            parts.append(f"sport {self.sport}")

        if self.dest:
            parts.append(f"to {self.dest}")

        if self.dport:
            parts.append(f"dport {self.dport}")

        status = "enabled" if self.enable else "disabled"
        parts.append(f"({status})")

        return " ".join(parts)


class _FirewallBase:
    """Part of the API that all the firewalls have."""

    def __init__(self, proxmox: Any, resource: Any, target: str) -> None:
        """
        Initialize the common part.

        Args:
            proxmox: ProxmoxAPI instance
            resource: Resource of the firewall
            target: What the firewall protects, for the logs
        """
        self.proxmox = proxmox
        self._fw_resource = resource
        self._target = target


class _RulesMixin(_FirewallBase):
    """
    Rules of a firewall.

    A rule is known by its position, which changes when another one is added, moved or
    deleted. The digest of a rule tells Proxmox which version of the list it was read from:
    give it back with a change, and Proxmox refuses it if the list changed meanwhile.
    """

    @property
    def _rules_resource(self) -> Any:
        """Resource of the list of rules."""
        return self._fw_resource.rules

    async def get_rules(self) -> list[FirewallRule]:
        """
        Get all firewall rules.

        Returns:
            List of FirewallRule instances
        """
        return [FirewallRule.from_dict(rule) for rule in await self._rules_resource.get()]

    async def get_rule(self, pos: int) -> FirewallRule:
        """
        Get specific firewall rule by position.

        Args:
            pos: Rule position (0-indexed)

        Returns:
            FirewallRule instance
        """
        return FirewallRule.from_dict(await self._rules_resource(pos).get())

    async def add_rule(
        self, rule: FirewallRule, *, pos: int | None = None, digest: str | None = None
    ) -> None:
        """
        Add new firewall rule.

        Args:
            rule: FirewallRule to add
            pos: Position of the rule (default: first)
            digest: Refuse the change if the rules are not at this version anymore
        """
        await self._rules_resource.post(**rule.to_dict(), pos=pos, digest=digest)

        logger.info(f"Added firewall rule for {self._target}: {rule}")

    async def update_rule(
        self,
        pos: int,
        rule: FirewallRule,
        *,
        delete: list[str] | None = None,
        digest: str | None = None,
    ) -> None:
        """
        Update existing firewall rule.

        Args:
            pos: Rule position to update
            rule: New rule configuration. The fields that it does not set are kept
            delete: Fields to clear (such as "source")
            digest: Refuse the change if the rules are not at this version anymore
        """
        await self._rules_resource(pos).put(
            **rule.to_dict(), delete=",".join(delete) if delete else None, digest=digest
        )

        logger.info(f"Updated firewall rule {pos} for {self._target}: {rule}")

    async def delete_rule(self, pos: int, *, digest: str | None = None) -> None:
        """
        Delete firewall rule.

        Args:
            pos: Rule position to delete
            digest: Refuse the change if the rules are not at this version anymore
        """
        await self._rules_resource(pos).delete(digest=digest)

        logger.info(f"Deleted firewall rule {pos} for {self._target}")

    async def move_rule(self, pos: int, new_pos: int, *, digest: str | None = None) -> None:
        """
        Move rule to new position.

        Args:
            pos: Current position
            new_pos: Target position
            digest: Refuse the change if the rules are not at this version anymore
        """
        await self._rules_resource(pos).put(moveto=new_pos, digest=digest)

        logger.info(f"Moved rule {pos} to {new_pos} for {self._target}")

    async def allow_port(
        self,
        port: int | str,
        proto: FirewallProtocol | str = FirewallProtocol.TCP,
        source: str | None = None,
        comment: str | None = None,
    ) -> None:
        """
        Add rule to allow specific port.

        Args:
            port: Port number or range ("8000:8010")
            proto: Protocol (tcp, udp, etc.)
            source: Optional source IP/CIDR
            comment: Optional comment
        """
        await self.add_rule(
            FirewallRule(
                action=FirewallRuleAction.ACCEPT,
                type=FirewallRuleType.IN,
                proto=proto,
                dport=port,
                source=source,
                comment=comment or f"Allow {proto.upper()} port {port}",
            )
        )

    async def allow_ssh(self, source: str | None = None) -> None:
        """
        Add rule to allow SSH (port 22).

        Args:
            source: Optional source IP/CIDR to restrict access
        """
        await self.allow_port(22, source=source, comment="Allow SSH")

    async def allow_http(self, source: str | None = None) -> None:
        """
        Add rule to allow HTTP (port 80).

        Args:
            source: Optional source IP/CIDR to restrict access
        """
        await self.allow_port(80, source=source, comment="Allow HTTP")

    async def allow_https(self, source: str | None = None) -> None:
        """
        Add rule to allow HTTPS (port 443).

        Args:
            source: Optional source IP/CIDR to restrict access
        """
        await self.allow_port(443, source=source, comment="Allow HTTPS")

    async def block_ip(self, ip: str, comment: str | None = None) -> None:
        """
        Add rule to block specific IP.

        Args:
            ip: IP address or CIDR to block
            comment: Optional comment
        """
        await self.add_rule(
            FirewallRule(
                action=FirewallRuleAction.DROP,
                type=FirewallRuleType.IN,
                source=ip,
                comment=comment or f"Block {ip}",
            )
        )


class _OptionsMixin(_FirewallBase):
    """Switch of a firewall."""

    async def enable(self) -> None:
        """Enable the firewall."""
        await self._fw_resource.options.put(enable=1)

        logger.info(f"Enabled firewall for {self._target}")

    async def disable(self) -> None:
        """Disable the firewall."""
        await self._fw_resource.options.put(enable=0)

        logger.info(f"Disabled firewall for {self._target}")

    async def _set_options(self, **options: Any) -> None:
        """Change the options that are not None."""
        await self._fw_resource.options.put(**options)

        logger.info(f"Updated firewall options for {self._target}")


class _ObjectsMixin(_FirewallBase):
    """Aliases and IP sets, which the rules can use instead of addresses."""

    # ============= Aliases Management =============

    async def get_aliases(self) -> list[FirewallAlias]:
        """
        Get all firewall aliases.

        Returns:
            List of FirewallAlias models
        """
        data = await self._fw_resource.aliases.get()
        return [FirewallAlias.from_dict(alias) for alias in data]

    async def get_alias(self, name: str) -> FirewallAlias:
        """
        Get a specific firewall alias by name.

        Args:
            name: Alias name

        Returns:
            FirewallAlias model

        Raises:
            ResourceException: If alias not found
        """
        data = await self._fw_resource.aliases(name).get()
        return FirewallAlias.from_dict(data)

    async def add_alias(self, name: str, cidr: str, comment: str | None = None) -> None:
        """
        Add firewall alias (IP/CIDR with a name).

        Args:
            name: Alias name
            cidr: IP address or CIDR
            comment: Optional comment
        """
        await self._fw_resource.aliases.post(name=name, cidr=cidr, comment=comment)

        logger.info(f"Added firewall alias '{name}' = {cidr} for {self._target}")

    async def update_alias(
        self,
        name: str,
        cidr: str,
        comment: str | None = None,
        *,
        rename: str | None = None,
        digest: str | None = None,
    ) -> None:
        """
        Update firewall alias.

        Args:
            name: Alias name
            cidr: New IP address or CIDR
            comment: New comment
            rename: New name
            digest: Refuse the change if the aliases are not at this version anymore
        """
        await self._fw_resource.aliases(name).put(
            cidr=cidr, comment=comment, rename=rename, digest=digest
        )

        logger.info(f"Updated firewall alias '{name}' for {self._target}")

    async def delete_alias(self, name: str, *, digest: str | None = None) -> None:
        """
        Delete firewall alias.

        Args:
            name: Alias name to delete
            digest: Refuse the change if the aliases are not at this version anymore
        """
        await self._fw_resource.aliases(name).delete(digest=digest)

        logger.info(f"Deleted firewall alias '{name}' for {self._target}")

    # ============= IPSet Management =============

    async def get_ipsets(self) -> list[FirewallIPSet]:
        """
        Get all IP sets.

        Returns:
            List of FirewallIPSet models
        """
        data = await self._fw_resource.ipset.get()
        return [FirewallIPSet.from_dict(ipset) for ipset in data]

    async def create_ipset(self, name: str, comment: str | None = None) -> None:
        """
        Create new IP set.

        Args:
            name: IP set name
            comment: Optional comment
        """
        await self._fw_resource.ipset.post(name=name, comment=comment)

        logger.info(f"Created IP set '{name}' for {self._target}")

    async def get_ipset_entries(self, name: str) -> list[FirewallIPSetEntry]:
        """
        Get entries in IP set.

        Args:
            name: IP set name

        Returns:
            List of FirewallIPSetEntry models
        """
        data = await self._fw_resource.ipset(name).get()
        return [FirewallIPSetEntry.from_dict(entry) for entry in data]

    async def add_ipset_entry(
        self, ipset_name: str, cidr: str, comment: str | None = None, nomatch: bool = False
    ) -> None:
        """
        Add entry to IP set.

        Args:
            ipset_name: IP set name
            cidr: IP address or CIDR
            comment: Optional comment
            nomatch: Exclude this IP from the set
        """
        await self._fw_resource.ipset(ipset_name).post(
            cidr=cidr, comment=comment, nomatch=nomatch or None
        )

        logger.info(f"Added {cidr} to IP set '{ipset_name}' for {self._target}")

    async def update_ipset_entry(
        self,
        ipset_name: str,
        cidr: str,
        comment: str | None = None,
        nomatch: bool | None = None,
        *,
        digest: str | None = None,
    ) -> None:
        """
        Update IP set entry.

        Args:
            ipset_name: IP set name
            cidr: IP address or CIDR
            comment: New comment
            nomatch: New nomatch value
            digest: Refuse the change if the set is not at this version anymore
        """
        await self._fw_resource.ipset(ipset_name)(cidr).put(
            comment=comment, nomatch=nomatch, digest=digest
        )

        logger.info(f"Updated {cidr} in IP set '{ipset_name}' for {self._target}")

    async def delete_ipset_entry(
        self, ipset_name: str, cidr: str, *, digest: str | None = None
    ) -> None:
        """
        Delete entry from IP set.

        Args:
            ipset_name: IP set name
            cidr: IP address or CIDR to remove
            digest: Refuse the change if the set is not at this version anymore
        """
        await self._fw_resource.ipset(ipset_name)(cidr).delete(digest=digest)

        logger.info(f"Deleted {cidr} from IP set '{ipset_name}' for {self._target}")

    async def delete_ipset(self, name: str, *, force: bool = False) -> None:
        """
        Delete entire IP set.

        Args:
            name: IP set name
            force: Delete it even if it has entries
        """
        await self._fw_resource.ipset(name).delete(force=force or None)

        logger.info(f"Deleted IP set '{name}' for {self._target}")

    # ============= References =============

    async def get_refs(
        self, ref_type: Literal["alias", "ipset"] | None = None
    ) -> list[FirewallRef]:
        """
        Get firewall references (aliases and IP sets that can be used in rules).

        Args:
            ref_type: Filter by type ("alias" or "ipset"), None for all

        Returns:
            List of FirewallRef models showing available references
        """
        data = await self._fw_resource.refs.get(type=ref_type)
        return [FirewallRef.from_dict(ref) for ref in data]

    async def get_refs_raw(self) -> ResponseData:
        """
        Get firewall references.

        Returns:
            Reference information
        """
        return await self._fw_resource.refs.get()


class _LogMixin(_FirewallBase):
    """Log of a firewall."""

    async def get_log(
        self,
        limit: int | None = None,
        start: int | None = None,
        since: int | None = None,
        until: int | None = None,
    ) -> list[FirewallLogEntry]:
        """
        Read firewall log.

        Args:
            limit: Maximum number of entries to return
            start: Start offset
            since: Display log since this UNIX epoch
            until: Display log until this UNIX epoch

        Returns:
            List of FirewallLogEntry models
        """
        data = await self._fw_resource.log.get(limit=limit, start=start, since=since, until=until)
        return [FirewallLogEntry.from_dict(entry) for entry in data]

    async def get_log_raw(self) -> ResponseData:
        """
        Get firewall log.

        Returns:
            Firewall log entries
        """
        return await self._fw_resource.log.get()


class FirewallManager(_RulesMixin, _OptionsMixin, _ObjectsMixin, _LogMixin):
    """
    High-level async firewall management for Proxmox VMs and Containers.

    Provides convenient methods for managing VM/CT firewall rules, options,
    aliases, and IP sets with full type safety.

    Example:
        async with await ProxmoxAPI.create(...) as proxmox:
            # For QEMU VM
            fw = FirewallManager(proxmox, "pve", 100)

            # For LXC Container
            fw = FirewallManager(proxmox, "pve", 100, vm_type="lxc")

            # Add rule to allow SSH
            await fw.add_rule(
                FirewallRule(
                    action=FirewallRuleAction.ACCEPT,
                    type=FirewallRuleType.IN,
                    proto=FirewallProtocol.TCP,
                    dport=22,
                    comment="Allow SSH",
                )
            )

            # Enable firewall
            await fw.enable()
    """

    def __init__(
        self, proxmox: Any, node: str, vmid: int, vm_type: Literal["qemu", "lxc"] = "qemu"
    ) -> None:
        """
        Initialize firewall manager.

        Args:
            proxmox: ProxmoxAPI instance
            node: Node name
            vmid: VM/Container ID
            vm_type: Type of virtualization ("qemu" for VMs, "lxc" for containers)
        """
        node_resource = proxmox.nodes(node)
        guest = node_resource.lxc(vmid) if vm_type == "lxc" else node_resource.qemu(vmid)
        super().__init__(proxmox, guest.firewall, f"VM {vmid}")
        self.node = node
        self.vmid = vmid
        self.vm_type = vm_type

    async def get_options(self) -> FirewallOptions:
        """
        Get firewall options.

        Returns:
            Firewall options model with easy attribute access
        """
        return FirewallOptions.from_dict(await self._fw_resource.options.get())

    async def set_options(
        self,
        *,
        enable: bool | None = None,
        dhcp: bool | None = None,
        ipfilter: bool | None = None,
        log_level_in: FirewallLogLevel | str | None = None,
        log_level_out: FirewallLogLevel | str | None = None,
        macfilter: bool | None = None,
        ndp: bool | None = None,
        policy_in: Literal["ACCEPT", "REJECT", "DROP"] | None = None,
        policy_out: Literal["ACCEPT", "REJECT", "DROP"] | None = None,
        radv: bool | None = None,
        digest: str | None = None,
    ) -> None:
        """
        Set firewall options.

        Args:
            enable: Enable/disable firewall
            dhcp: Enable DHCP
            ipfilter: Enable default IP filters
            log_level_in: Log level for incoming traffic
            log_level_out: Log level for outgoing traffic
            macfilter: Enable MAC address filter
            ndp: Enable NDP (Neighbor Discovery Protocol)
            policy_in: Default policy for incoming traffic
            policy_out: Default policy for outgoing traffic
            radv: Allow sending Router Advertisement
            digest: Refuse the change if the options are not at this version anymore
        """
        await self._set_options(
            enable=enable,
            dhcp=dhcp,
            ipfilter=ipfilter,
            log_level_in=log_level_in,
            log_level_out=log_level_out,
            macfilter=macfilter,
            ndp=ndp,
            policy_in=policy_in,
            policy_out=policy_out,
            radv=radv,
            digest=digest,
        )


class NodeFirewallManager(_RulesMixin, _OptionsMixin, _LogMixin):
    """
    Firewall of a node of the cluster.

    Example:
        fw = NodeFirewallManager(proxmox, "pve")
        await fw.allow_port(8006, source="10.0.0.0/24")
        await fw.set_options(log_level_in="info")
    """

    def __init__(self, proxmox: Any, node: str) -> None:
        """
        Initialize node firewall manager.

        Args:
            proxmox: ProxmoxAPI instance
            node: Node name
        """
        super().__init__(proxmox, proxmox.nodes(node).firewall, f"node {node}")
        self.node = node

    async def get_options(self) -> NodeFirewallOptions:
        """
        Get firewall options.

        Returns:
            Firewall options model with easy attribute access
        """
        return NodeFirewallOptions.from_dict(await self._fw_resource.options.get())

    async def set_options(
        self,
        *,
        enable: bool | None = None,
        log_level_in: FirewallLogLevel | str | None = None,
        log_level_out: FirewallLogLevel | str | None = None,
        log_level_forward: FirewallLogLevel | str | None = None,
        log_nf_conntrack: bool | None = None,
        ndp: bool | None = None,
        nf_conntrack_allow_invalid: bool | None = None,
        nf_conntrack_helpers: str | None = None,
        nf_conntrack_max: int | None = None,
        nf_conntrack_tcp_timeout_established: int | None = None,
        nf_conntrack_tcp_timeout_syn_recv: int | None = None,
        nftables: bool | None = None,
        nosmurfs: bool | None = None,
        protection_synflood: bool | None = None,
        protection_synflood_burst: int | None = None,
        protection_synflood_rate: int | None = None,
        smurf_log_level: FirewallLogLevel | str | None = None,
        tcp_flags_log_level: FirewallLogLevel | str | None = None,
        tcpflags: bool | None = None,
        delete: list[str] | None = None,
        digest: str | None = None,
    ) -> None:
        """
        Set firewall options.

        Args:
            enable: Enable/disable firewall
            log_level_in: Log level for incoming traffic
            log_level_out: Log level for outgoing traffic
            log_level_forward: Log level for forwarded traffic
            log_nf_conntrack: Log the tracked connections
            ndp: Enable NDP (Neighbor Discovery Protocol)
            nf_conntrack_allow_invalid: Allow invalid packets on connection tracking
            nf_conntrack_helpers: Comma-separated list of the conntrack helpers to enable
            nf_conntrack_max: Maximum number of tracked connections
            nf_conntrack_tcp_timeout_established: Timeout of established connections
            nf_conntrack_tcp_timeout_syn_recv: Timeout of connections being opened
            nftables: Use the firewall based on nftables
            nosmurfs: Enable SMURFS filter
            protection_synflood: Enable the protection against SYN floods
            protection_synflood_burst: SYN packets accepted at once from a source
            protection_synflood_rate: SYN packets accepted per second from a source
            smurf_log_level: Log level for SMURFS filter
            tcp_flags_log_level: Log level for illegal TCP flags
            tcpflags: Filter illegal combinations of TCP flags
            delete: Options to set back to their default
            digest: Refuse the change if the options are not at this version anymore
        """
        await self._set_options(
            enable=enable,
            log_level_in=log_level_in,
            log_level_out=log_level_out,
            log_level_forward=log_level_forward,
            log_nf_conntrack=log_nf_conntrack,
            ndp=ndp,
            nf_conntrack_allow_invalid=nf_conntrack_allow_invalid,
            nf_conntrack_helpers=nf_conntrack_helpers,
            nf_conntrack_max=nf_conntrack_max,
            nf_conntrack_tcp_timeout_established=nf_conntrack_tcp_timeout_established,
            nf_conntrack_tcp_timeout_syn_recv=nf_conntrack_tcp_timeout_syn_recv,
            nftables=nftables,
            nosmurfs=nosmurfs,
            protection_synflood=protection_synflood,
            protection_synflood_burst=protection_synflood_burst,
            protection_synflood_rate=protection_synflood_rate,
            smurf_log_level=smurf_log_level,
            tcp_flags_log_level=tcp_flags_log_level,
            tcpflags=tcpflags,
            delete=",".join(delete) if delete else None,
            digest=digest,
        )


class SecurityGroupManager(_RulesMixin):
    """
    Rules of a security group, defined once for the cluster and used by many firewalls.

    Example:
        group = SecurityGroupManager(proxmox, "web")
        await group.allow_http()

        # Use the group in the firewall of a VM
        await FirewallManager(proxmox, "pve", 100).add_rule(FirewallRule("web", "group"))
    """

    def __init__(self, proxmox: Any, group: str) -> None:
        """
        Initialize security group manager.

        Args:
            proxmox: ProxmoxAPI instance
            group: Name of an existing security group
        """
        super().__init__(proxmox, proxmox.cluster.firewall.groups(group), f"group {group}")
        self.group = group

    @property
    def _rules_resource(self) -> Any:
        return self._fw_resource


class ClusterFirewallManager(_RulesMixin, _OptionsMixin, _ObjectsMixin):
    """
    Firewall of the cluster: its rules, security groups, and shared aliases and IP sets.

    No other firewall works until this one is enabled. Its rules apply to every node: allow
    your own access (ports 22 and 8006) before you enable it.

    Example:
        fw = ClusterFirewallManager(proxmox)
        await fw.create_ipset("admins")
        await fw.add_ipset_entry("admins", "10.0.0.0/24")
        await fw.create_group("web", comment="HTTP and HTTPS")
        await fw.group("web").allow_https()
    """

    def __init__(self, proxmox: Any) -> None:
        """
        Initialize cluster firewall manager.

        Args:
            proxmox: ProxmoxAPI instance
        """
        super().__init__(proxmox, proxmox.cluster.firewall, "the cluster")

    async def get_options(self) -> ClusterFirewallOptions:
        """
        Get firewall options.

        Returns:
            Firewall options model with easy attribute access
        """
        return ClusterFirewallOptions.from_dict(await self._fw_resource.options.get())

    async def set_options(
        self,
        *,
        enable: bool | None = None,
        ebtables: bool | None = None,
        log_ratelimit: str | None = None,
        policy_in: Literal["ACCEPT", "REJECT", "DROP"] | None = None,
        policy_out: Literal["ACCEPT", "REJECT", "DROP"] | None = None,
        policy_forward: Literal["ACCEPT", "DROP"] | None = None,
        delete: list[str] | None = None,
        digest: str | None = None,
    ) -> None:
        """
        Set firewall options.

        Args:
            enable: Enable/disable the firewall of the whole cluster
            ebtables: Enable ebtables rules
            log_ratelimit: Log rate limit, such as "enable=1,rate=1/second,burst=5"
            policy_in: Default policy for incoming traffic
            policy_out: Default policy for outgoing traffic
            policy_forward: Default policy for forwarded traffic
            delete: Options to set back to their default
            digest: Refuse the change if the options are not at this version anymore
        """
        await self._set_options(
            enable=enable,
            ebtables=ebtables,
            log_ratelimit=log_ratelimit,
            policy_in=policy_in,
            policy_out=policy_out,
            policy_forward=policy_forward,
            delete=",".join(delete) if delete else None,
            digest=digest,
        )

    async def get_macros(self) -> list[FirewallMacro]:
        """
        Get the macros that the rules can use.

        Returns:
            List of FirewallMacro models
        """
        data = await self._fw_resource.macros.get()
        return [FirewallMacro.from_dict(macro) for macro in data]

    # ============= Security Groups =============

    def group(self, name: str) -> SecurityGroupManager:
        """
        Get the manager of the rules of a security group.

        Args:
            name: Name of the group

        Returns:
            SecurityGroupManager
        """
        return SecurityGroupManager(self.proxmox, name)

    async def get_groups(self) -> list[FirewallGroup]:
        """
        Get all security groups.

        Returns:
            List of FirewallGroup models
        """
        data = await self._fw_resource.groups.get()
        return [FirewallGroup.from_dict(group) for group in data]

    async def create_group(self, name: str, comment: str | None = None) -> None:
        """
        Create a security group.

        Args:
            name: Name of the group
            comment: Optional comment
        """
        await self._fw_resource.groups.post(group=name, comment=comment)

        logger.info(f"Created security group '{name}'")

    async def update_group(
        self,
        name: str,
        *,
        rename: str | None = None,
        comment: str | None = None,
        digest: str | None = None,
    ) -> None:
        """
        Rename a security group or change its comment.

        Args:
            name: Name of the group
            rename: New name
            comment: New comment
            digest: Refuse the change if the groups are not at this version anymore
        """
        # For Proxmox, "rename" is the group to change, and "group" its new name
        await self._fw_resource.groups.post(
            group=rename or name, rename=name, comment=comment, digest=digest
        )

        logger.info(f"Updated security group '{name}'")

    async def delete_group(self, name: str) -> None:
        """
        Delete a security group, which must not have any rule left.

        Args:
            name: Name of the group
        """
        await self._fw_resource.groups(name).delete()

        logger.info(f"Deleted security group '{name}'")


__all__ = [
    "ClusterFirewallManager",
    "ClusterFirewallOptions",
    "FirewallAlias",
    "FirewallGroup",
    "FirewallIPSet",
    "FirewallIPSetEntry",
    "FirewallLogEntry",
    "FirewallLogLevel",
    "FirewallMacro",
    "FirewallManager",
    "FirewallOptions",
    "FirewallProtocol",
    "FirewallRef",
    "FirewallRule",
    "FirewallRuleAction",
    "FirewallRuleType",
    "NodeFirewallManager",
    "NodeFirewallOptions",
    "SecurityGroupManager",
]
