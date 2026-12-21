# Proxmoxer Async

**Modern async Python wrapper for Proxmox REST API**

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE.txt)
[![Async](https://img.shields.io/badge/async-100%25-brightgreen.svg)](.)

---

## Features

- **Async** - HTTPS (aiohttp), SSH (asyncssh) and local backends
- **Typed** - `PVE` completes the paths and the parameters of Proxmox VE 9.3 in your editor
- **Safe retries** - A read is sent again after a failure, a write only if it was never sent
- **Helpers** - Firewall, VMs, storage, Ceph, SDN... all checked against the API of Proxmox
- **Tools** - Uploads, downloads and tasks

---

## Quick Start

### Installation

```bash
pip install git+https://github.com/pastanetwork/async-proxmoxer
```

### Basic Usage

```python
import asyncio
from proxmoxer import ProxmoxAPI


async def main():
    async with await ProxmoxAPI.create(
        host="10.0.0.1",
        user="root@pam",
        password="secret",
        verify_ssl=False,
    ) as proxmox:
        # Get nodes
        nodes = await proxmox.nodes.get()
        print(f"Found {len(nodes)} nodes")

        # Get VMs on a node
        vms = await proxmox.nodes("pve").qemu.get()
        for vm in vms:
            print(f"VM {vm['vmid']}: {vm['name']}")


asyncio.run(main())
```

### Completion and Type Checking

`PVE` is a `ProxmoxAPI` whose paths, parameters and answers are known by editors, mypy and pyright.
The names that contain a dash in the API are written with an underscore.

```python
from proxmoxer import PVE

async with await PVE.create(host="10.0.0.1", user="root@pam", password="secret") as pve:
    vm = pve.nodes("pve1").qemu(100)
    await vm.migrate.post(target="pve2", with_local_disks=True)
    info = await vm.agent.get_osinfo.get()
```

It only knows the API of Proxmox VE 9.3. To call something else, or another product, use
`ProxmoxAPI`, which accepts any path and sends the names as they are written.

### Firewall Management

```python
from proxmoxer import ProxmoxAPI, FirewallManager

async with await ProxmoxAPI.create(...) as proxmox:
    # For QEMU VMs (default)
    fw = FirewallManager(proxmox, "pve", 100)

    # For LXC Containers
    fw = FirewallManager(proxmox, "pve", 100, vm_type="lxc")

    # Enable firewall
    await fw.enable()

    # Allow SSH from specific network
    await fw.allow_ssh(source="192.168.1.0/24")

    # Allow HTTP/HTTPS
    await fw.allow_http()
    await fw.allow_https()

    # Block malicious IP
    await fw.block_ip("1.2.3.4", comment="Attacker")

    # Get options - returns FirewallOptions model
    options = await fw.get_options()
    print(f"Firewall enabled: {options.enable}")
    print(f"Policy IN: {options.policy_in}")
    print(f"DHCP: {options.dhcp}")

    # Get all aliases - returns list[FirewallAlias]
    aliases = await fw.get_aliases()
    for alias in aliases:
        print(f"{alias.name}: {alias.cidr}")

    # Get specific alias by name
    alias = await fw.get_alias("admin_workstation")
    print(f"{alias.name}: {alias.cidr} - {alias.comment}")

    # Get IP sets - returns list[FirewallIPSet]
    ipsets = await fw.get_ipsets()
    for ipset in ipsets:
        entries = await fw.get_ipset_entries(ipset.name)
        for entry in entries:
            print(f"{ipset.name}: {entry.cidr}")
```

The nodes and the cluster have their own managers, with the same methods for the rules:

```python
from proxmoxer.helpers import ClusterFirewallManager, NodeFirewallManager

cluster = ClusterFirewallManager(proxmox)
await cluster.create_group("web", comment="Web servers")
await cluster.group("web").allow_https()

await NodeFirewallManager(proxmox, "pve").allow_ssh(source="192.168.1.0/24")

# Refused by Proxmox if someone changed the rules since they were read
rules = await cluster.get_rules()
await cluster.delete_rule(0, digest=rules[0].digest)
```

### Concurrent Operations

```python
# Fetch multiple resources in parallel
nodes, storages, vms = await asyncio.gather(
    proxmox.nodes.get(),
    proxmox.storage.get(),
    proxmox.nodes("pve").qemu.get(),
)
```

### File Operations

```python
from proxmoxer.tools import Files

files = Files(proxmox, "pve", "local")

# Upload ISO with checksum validation
await files.upload_local_file_to_storage(
    "/path/to/ubuntu.iso",
    do_checksum_check=True,
    wait_for_task=True,
)
```

### Task Monitoring

```python
from proxmoxer.tools import Tasks

# Start VM
upid = await proxmox.nodes("pve").qemu(100).status.start.post()

# Wait for completion
result = await Tasks.wait_for_task(proxmox, upid, timeout=300)

print(f"Task completed: {result['exitstatus']}")
```

---

## Documentation

- **[examples/](examples/)** - Runnable examples

---

## Supported Backends

### HTTPS (Recommended)
```python
proxmox = await ProxmoxAPI.create(
    host="proxmox.example.com",
    user="root@pam",
    password="secret",
    backend="https",  # Default
)
```

### SSH
```python
proxmox = await ProxmoxAPI.create(
    host="proxmox.example.com",
    user="root",
    private_key="/path/to/key",
    backend="ssh",
)
```

The key of the host must be in `~/.ssh/known_hosts`, or in the file given as `known_hosts`. Other
options: `password`, `passphrase`, `config_file`, `sudo`, `forward_ssh_agent`, `timeout`, and
`verify_host_key=False` for tests.

### Local (on Proxmox host)
```python
proxmox = await ProxmoxAPI.create(
    backend="local",
    service="PVE",
)
```

---

## Authentication

### Password (with auto-renewal)
```python
proxmox = await ProxmoxAPI.create(
    host="proxmox.example.com",
    user="root@pam",
    password="secret",
)
```

### API Token (recommended for automation)

**Method 1: Separate user and token name**
```python
proxmox = await ProxmoxAPI.create(
    host="proxmox.example.com",
    user="root@pam",
    token_name="my-token",
    token_value="xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
)
```

**Method 2: Full token ID (convenient - no need to split user and token)**
```python
proxmox = await ProxmoxAPI.create(
    host="proxmox.example.com",
    full_token_id="root@pam!my-token",
    token_value="xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
)
```

**Note**: The `full_token_id` parameter automatically parses the format `user@realm!tokenname` and splits it internally. This is more convenient when you have the full token ID from Proxmox.

---

## Examples

### Example 1: Basic VM Operations
```python
async with await ProxmoxAPI.create(...) as proxmox:
    # Create VM
    await proxmox.nodes("pve").qemu.create(
        vmid=100,
        name="test-vm",
        memory=2048,
        cores=2,
    )

    # Start VM
    upid = await proxmox.nodes("pve").qemu(100).status.start.post()

    # Wait for start
    await Tasks.wait_for_task(proxmox, upid)

    # Get status
    status = await proxmox.nodes("pve").qemu(100).status.current.get()
    print(f"VM status: {status['status']}")
```

### Example 2: Batch Operations
```python
# Start multiple VMs concurrently
upids = await asyncio.gather(
    proxmox.nodes("pve").qemu(100).status.start.post(),
    proxmox.nodes("pve").qemu(101).status.start.post(),
    proxmox.nodes("pve").qemu(102).status.start.post(),
)

# Wait for all
results = await Tasks.wait_for_multiple_tasks(proxmox, upids)
```

### Example 3: Complete Firewall Setup
```python
fw = FirewallManager(proxmox, "pve", 100)

# Configure options
await fw.set_options(
    enable=True,
    policy_in="DROP",  # Drop all by default
    policy_out="ACCEPT",
    log_level_in=FirewallLogLevel.INFO,
)

# Create IP set for trusted IPs
await fw.create_ipset("trusted_ips")
await fw.add_ipset_entry("trusted_ips", "192.168.1.100")
await fw.add_ipset_entry("trusted_ips", "10.0.10.0/24")

# Allow from trusted IPs
from proxmoxer import FirewallRule, FirewallRuleAction, FirewallRuleType

rule = FirewallRule(
    action=FirewallRuleAction.ACCEPT,
    type=FirewallRuleType.IN,
    source="+trusted_ips",  # Reference IP set
    comment="Allow trusted IPs",
)
await fw.add_rule(rule)

# Allow web traffic
await fw.allow_http()
await fw.allow_https()
```

---

## Development

### Setup
```bash
pip install -e .[dev]
pre-commit install
```

### Linting, Formatting & Types
```bash
pre-commit run --all-files
```

### Testing
```bash
pytest
```

The tests use local HTTPS and SSH servers. Those of `tests/integration` also run against a real
Proxmox VE when `PROXMOX_TEST_HOST` is set: they change it, so use a throwaway one, as the CI does
with a container. See [their conftest](tests/integration/conftest.py).

### New Version of Proxmox VE

[api_extraction](api_extraction/README.md) generates the types of `PVE` again and lists the helpers
that no longer match.

### Run Examples
```bash
cd examples
python async_examples.py
python firewall_example.py
```

---

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create feature branch: `git checkout -b feature/my-feature`
3. Check the code: `pre-commit run --all-files`
4. Run tests: `pytest`
5. Commit: `git commit -m "feat: description"`
6. Push: `git push origin feature/my-feature`
7. Create Pull Request

---

## License

MIT License - see [LICENSE](LICENSE.txt) file

---

## Credits

- **Original Author**: Oleg Butovich
- **Async Migration**: Complete refactoring 2025
- **Libraries**: aiohttp, asyncssh, aiofiles

---

## Links

- **Changelog**: [CHANGELOG.md](CHANGELOG.md)
- **Original library**: https://github.com/proxmoxer/proxmoxer
- **Proxmox API**: https://pve.proxmox.com/pve-docs/api-viewer/
