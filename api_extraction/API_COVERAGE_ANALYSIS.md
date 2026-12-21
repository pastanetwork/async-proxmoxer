# Proxmox API coverage

Written by `extract_and_combine.py`, which calls every helper and compares the requests
that they send with the API of Proxmox VE 9.3.1. Do not edit.

Everything can be called without a helper: `proxmox.nodes(node).qemu(vmid).config.get()`.

- **Operations of the API:** 716
- **Operations used by a helper:** 333 (47%)
- **Methods of the helpers:** 364
- **Methods that send a request the API does not accept:** 0
- **Methods that cannot read the answer of the API:** 0

## Helpers

| Module | Methods | Operations |
|--------|---------|------------|
| access | 27 | 27 |
| ceph | 34 | 32 |
| cluster | 36 | 36 |
| disks | 20 | 16 |
| firewall | 93 | 79 |
| nodes | 73 | 88 |
| notifications | 16 | 15 |
| pools | 10 | 5 |
| sdn | 29 | 29 |
| storage | 15 | 5 |
| tasks | 11 | 5 |

## Coverage by area

| Area | Operations | Covered | |
|------|------------|---------|---|
| /nodes/{node}/qemu | 101 | 48 | 48% |
| /cluster/sdn | 78 | 29 | 37% |
| /nodes/{node}/lxc | 62 | 37 | 60% |
| /nodes/{node}/ceph | 43 | 30 | 70% |
| /cluster/firewall | 31 | 29 | 94% |
| /cluster/notifications | 31 | 15 | 48% |
| /cluster/ha | 23 | 13 | 57% |
| /nodes/{node}/storage | 20 | 5 | 25% |
| /nodes/{node}/disks | 18 | 16 | 89% |
| /cluster/mapping | 16 | 0 | 0% |
| /cluster/acme | 15 | 8 | 53% |
| /nodes/{node}/apt | 13 | 7 | 54% |
| /access/users | 12 | 10 | 83% |
| /nodes/{node}/sdn | 12 | 0 | 0% |
| /cluster/ceph | 10 | 2 | 20% |
| /cluster/config | 10 | 0 | 0% |
| /nodes/{node}/firewall | 9 | 8 | 89% |
| /nodes/{node}/san | 9 | 0 | 0% |
| /nodes/{node}/scan | 9 | 0 | 0% |
| /cluster/multipath | 8 | 0 | 0% |
| /nodes/{node}/certificates | 8 | 6 | 75% |
| /cluster/jobs | 7 | 0 | 0% |
| /cluster/metrics | 7 | 0 | 0% |
| /cluster/qemu | 7 | 0 | 0% |
| /nodes/{node}/network | 7 | 7 | 100% |
| /nodes/{node}/services | 7 | 6 | 86% |
| /pools | 7 | 5 | 71% |
| /access/domains | 6 | 2 | 33% |
| /access/tfa | 6 | 1 | 17% |
| /cluster/backup | 6 | 5 | 83% |
| /cluster/bulk-action | 6 | 0 | 0% |
| /nodes/{node}/capabilities | 6 | 0 | 0% |
| /access/groups | 5 | 5 | 100% |
| /access/roles | 5 | 5 | 100% |
| /cluster/replication | 5 | 5 | 100% |
| /nodes/{node}/hardware | 5 | 0 | 0% |
| /nodes/{node}/replication | 5 | 0 | 0% |
| /nodes/{node}/tasks | 5 | 4 | 80% |
| /storage | 5 | 5 | 100% |
| /nodes/{node}/subscription | 4 | 4 | 100% |
| /plugins | 4 | 0 | 0% |
| /access/openid | 3 | 0 | 0% |
| /nodes/{node}/vzdump | 3 | 1 | 33% |
| /access/acl | 2 | 2 | 100% |
| /access/ticket | 2 | 0 | 0% |
| /cluster/backup-info | 2 | 0 | 0% |
| /cluster/options | 2 | 2 | 100% |
| /cluster/san | 2 | 0 | 0% |
| /nodes | 2 | 0 | 0% |
| /nodes/{node}/access-log | 2 | 0 | 0% |
| /nodes/{node}/aplinfo | 2 | 0 | 0% |
| /nodes/{node}/config | 2 | 0 | 0% |
| /nodes/{node}/dns | 2 | 0 | 0% |
| /nodes/{node}/hosts | 2 | 0 | 0% |
| /nodes/{node}/status | 2 | 2 | 100% |
| /nodes/{node}/time | 2 | 2 | 100% |
| /access | 1 | 0 | 0% |
| /access/password | 1 | 1 | 100% |
| /access/permissions | 1 | 1 | 100% |
| /access/vncticket | 1 | 0 | 0% |
| /cluster | 1 | 0 | 0% |
| /cluster/log | 1 | 0 | 0% |
| /cluster/nextid | 1 | 1 | 100% |
| /cluster/resources | 1 | 1 | 100% |
| /cluster/status | 1 | 1 | 100% |
| /cluster/tasks | 1 | 1 | 100% |
| /nodes/{node}/execute | 1 | 0 | 0% |
| /nodes/{node}/journal | 1 | 0 | 0% |
| /nodes/{node}/maintenance | 1 | 0 | 0% |
| /nodes/{node}/migrateall | 1 | 0 | 0% |
| /nodes/{node}/netstat | 1 | 0 | 0% |
| /nodes/{node}/query-oci-repo-tags | 1 | 0 | 0% |
| /nodes/{node}/query-url-metadata | 1 | 0 | 0% |
| /nodes/{node}/report | 1 | 0 | 0% |
| /nodes/{node}/rrd | 1 | 0 | 0% |
| /nodes/{node}/rrddata | 1 | 0 | 0% |
| /nodes/{node}/spiceshell | 1 | 0 | 0% |
| /nodes/{node}/startall | 1 | 0 | 0% |
| /nodes/{node}/stopall | 1 | 0 | 0% |
| /nodes/{node}/suspendall | 1 | 0 | 0% |
| /nodes/{node}/syslog | 1 | 0 | 0% |
| /nodes/{node}/termproxy | 1 | 0 | 0% |
| /nodes/{node}/version | 1 | 1 | 100% |
| /nodes/{node}/vncshell | 1 | 0 | 0% |
| /nodes/{node}/vncwebsocket | 1 | 0 | 0% |
| /nodes/{node}/wakeonlan | 1 | 0 | 0% |
| /version | 1 | 0 | 0% |
