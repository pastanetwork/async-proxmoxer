"""Tests of the helpers whose requests are not a plain copy of their arguments."""

import base64

import pytest

from proxmoxer.helpers import (
    AccessManager,
    CephManager,
    ClusterFirewallManager,
    DiskManager,
    FirewallManager,
    FirewallProtocol,
    FirewallRule,
    FirewallRuleAction,
    FirewallRuleType,
    NodeFirewallManager,
    NodeManager,
    NotificationManager,
    PoolManager,
    StorageManager,
    TasksHelper,
    VMType,
)

from ..fake_proxmox import error
from ..test_https import parse_multipart

UPID = "UPID:n1:00001234:00005678:65A1B2C3:qmstart:100:root@pam:"


def b64(text):
    return base64.b64encode(text.encode()).decode()


def sent(server):
    """Method, path and form of the changes received."""
    return [
        (r.method, r.path, {k: v if len(v) > 1 else v[0] for k, v in {**r.query, **r.form}.items()})
        for r in server.received()
        if r.method != "GET"
    ]


class TestFirewall:
    RULE = FirewallRule(
        FirewallRuleAction.ACCEPT, FirewallRuleType.IN, proto=FirewallProtocol.TCP, dport=22
    )

    async def test_rule(self, server, proxmox):
        firewall = FirewallManager(proxmox, "n1", 100, vm_type="lxc")
        await firewall.add_rule(self.RULE)
        await firewall.update_rule(3, self.RULE, delete=["source", "log"], digest="abc")
        await firewall.move_rule(3, 0, digest="abc")
        await firewall.delete_rule(0, digest="def")

        rule = {"action": "ACCEPT", "type": "in", "enable": "1", "proto": "tcp", "dport": "22"}
        path = "/nodes/n1/lxc/100/firewall/rules"
        assert sent(server) == [
            ("POST", path, rule),
            ("PUT", f"{path}/3", {**rule, "delete": "source,log", "digest": "abc"}),
            ("PUT", f"{path}/3", {"moveto": "0", "digest": "abc"}),
            ("DELETE", f"{path}/0", {"digest": "def"}),
        ]

    async def test_changed_rules(self, server, proxmox):
        server.on(
            "GET",
            "/cluster/firewall/rules",
            [{"pos": 0, "type": "group", "action": "web", "digest": "abc", "ipversion": 4}],
        )
        firewall = ClusterFirewallManager(proxmox)
        (rule,) = await firewall.get_rules()
        assert (rule.digest, rule.ipversion) == ("abc", 4)
        # Read-only fields are not sent back
        assert rule.to_dict() == {"action": "web", "type": "group", "enable": 1}

    def test_repr(self):
        assert repr(self.RULE) == "IN ACCEPT TCP dport 22 (enabled)"

    async def test_cluster(self, server, proxmox):
        firewall = ClusterFirewallManager(proxmox)
        await firewall.create_group("web")
        await firewall.group("web").allow_https(source="+admins")
        await firewall.update_group("web", rename="www")
        await firewall.update_group("www", comment="Sites")
        await firewall.add_ipset_entry("admins", "10.0.0.0/24")
        await firewall.delete_ipset_entry("admins", "10.0.0.0/24")
        await firewall.set_options(enable=True, policy_in="DROP", delete=["log_ratelimit"])

        base = "/cluster/firewall"
        assert sent(server) == [
            ("POST", f"{base}/groups", {"group": "web"}),
            (
                "POST",
                f"{base}/groups/web",
                {
                    "action": "ACCEPT",
                    "type": "in",
                    "enable": "1",
                    "proto": "tcp",
                    "dport": "443",
                    "source": "+admins",
                    "comment": "Allow HTTPS",
                },
            ),
            ("POST", f"{base}/groups", {"group": "www", "rename": "web"}),
            ("POST", f"{base}/groups", {"group": "www", "rename": "www", "comment": "Sites"}),
            ("POST", f"{base}/ipset/admins", {"cidr": "10.0.0.0/24"}),
            ("DELETE", f"{base}/ipset/admins/10.0.0.0/24", {}),
            (
                "PUT",
                f"{base}/options",
                {"enable": "1", "policy_in": "DROP", "delete": "log_ratelimit"},
            ),
        ]

    async def test_node_options(self, server, proxmox):
        server.on("GET", "/nodes/n1/firewall/options", {"enable": 0, "nosmurfs": 1, "digest": "x"})
        options = await NodeFirewallManager(proxmox, "n1").get_options()
        assert (options.enable, options.nosmurfs, options.ndp) == (False, True, True)


class TestNotifications:
    async def test_lists(self, server, proxmox):
        manager = NotificationManager(proxmox)
        await manager.create_smtp_endpoint(
            "mail", "smtp.host", mailto=["a@x", "b@x"], from_address="pve@x", mode="starttls"
        )
        await manager.create_matcher(
            "m",
            ["mail", "gotify"],
            match_severity=["error", "warning"],
            match_field=["exact:type=vzdump,fencing", "exact:hostname=pve"],
        )
        await manager.test_endpoint("mail")

        assert sent(server) == [
            (
                "POST",
                "/cluster/notifications/endpoints/smtp",
                {
                    "name": "mail",
                    "server": "smtp.host",
                    "mode": "starttls",
                    "mailto": ["a@x", "b@x"],
                    "from-address": "pve@x",
                },
            ),
            (
                "POST",
                "/cluster/notifications/matchers",
                {
                    "name": "m",
                    "target": ["mail", "gotify"],
                    "mode": "all",
                    "match-field": ["exact:type=vzdump,fencing", "exact:hostname=pve"],
                    "match-severity": "error,warning",
                },
            ),
            ("POST", "/cluster/notifications/targets/mail/test", {}),
        ]

    async def test_smtp_without_sender(self, proxmox):
        with pytest.raises(ValueError, match="from_address"):
            await NotificationManager(proxmox).create_smtp_endpoint("mail", "smtp.host")

    async def test_webhook(self, server, proxmox):
        await NotificationManager(proxmox).create_webhook_endpoint(
            "hook",
            "https://host",
            header=["Content-Type: application/json", "name=X,value=abc"],
            body='{"text": "{{ title }}"}',
            secret="token: a:b",
        )
        assert sent(server)[0][2] == {
            "name": "hook",
            "url": "https://host",
            "method": "post",
            "header": [f"name=Content-Type,value={b64('application/json')}", "name=X,value=abc"],
            "body": b64('{"text": "{{ title }}"}'),
            "secret": f"name=token,value={b64('a:b')}",
        }

    async def test_read_matcher(self, server, proxmox):
        server.on(
            "GET",
            "/cluster/notifications/matchers/m",
            {"target": ["mail"], "match-severity": ["error,warning"], "mode": "any"},
        )
        matcher = await NotificationManager(proxmox).get_matcher("m")
        assert matcher.target == ["mail"]
        assert matcher.match_severity == ["error", "warning"]
        assert matcher.match_field is None


class TestCeph:
    async def test_osds(self, server, proxmox):
        """The answer is the CRUSH tree, here with a rack above the hosts."""

        def osd(number, status):
            return {"id": str(number), "type": "osd", "status": status, "crush_weight": 0.5}

        tree = {
            "type": "root",
            "children": [
                {
                    "type": "rack",
                    "children": [{"type": "host", "name": "n2", "children": [osd(3, "down")]}],
                },
                {"type": "host", "name": "n1", "children": [osd(1, "up"), osd(0, "up")]},
            ],
        }
        server.on("GET", "/nodes/n1/ceph/osd", {"flags": "", "root": {"children": [tree]}})

        osds = await CephManager(proxmox, "n1").list_osds()

        assert [(o.id, o.host, o.up, o.weight) for o in osds] == [
            (0, "n1", True, 0.5),
            (1, "n1", True, 0.5),
            (3, "n2", False, 0.5),
        ]

    async def test_flags(self, server, proxmox):
        server.on(
            "GET",
            "/cluster/ceph/flags",
            [{"name": "noout", "value": 1}, {"name": "pause", "value": 0}],
        )
        ceph = CephManager(proxmox, "n1")
        assert await ceph.get_flags() == {"noout": True, "pause": False}
        await ceph.set_flag("noout")
        await ceph.unset_flag("noout")
        assert sent(server) == [
            ("PUT", "/cluster/ceph/flags/noout", {"value": "1"}),
            ("PUT", "/cluster/ceph/flags/noout", {"value": "0"}),
        ]


class TestNodes:
    async def test_container(self, server, proxmox):
        node = NodeManager(proxmox, "n1")
        await node.clone_vm(100, 101, VMType.LXC, name="web")
        await node.migrate_vm(100, VMType.LXC, "n2", online=True, with_local_disks=True)
        with pytest.raises(ValueError, match="memory"):
            await node.create_snapshot(100, VMType.LXC, "s", vmstate=True)

        assert sent(server) == [
            ("POST", "/nodes/n1/lxc/100/clone", {"newid": "101", "hostname": "web", "full": "1"}),
            ("POST", "/nodes/n1/lxc/100/migrate", {"target": "n2", "restart": "1"}),
        ]

    @pytest.mark.parametrize("from_file", [True, False])
    async def test_upload(self, server, proxmox, tmp_path, from_file):
        path = tmp_path / "local"
        path.write_bytes(b"content")
        with path.open("rb") as file_obj:
            await NodeManager(proxmox, "n1").upload_to_storage(
                "local", "iso", "a.iso", file_obj if from_file else b"content"
            )

        (_, content), (head, data) = parse_multipart(server.received()[0])
        assert (content, data) == (b"iso", b"content")
        assert 'name="filename"; filename="a.iso"' in head

    async def test_disks(self, server, proxmox):
        server.on(
            "GET", "/nodes/n1/disks/list", [{"devpath": "/dev/a", "type": "ssd"}, {"type": "hdd"}]
        )
        server.on(
            "GET", "/nodes/n1/disks/lvm", {"children": [{"name": "pve", "size": 5, "free": 1}]}
        )
        disks = DiskManager(proxmox, "n1")
        assert [d.devpath for d in await disks.get_disks_by_type("ssd")] == ["/dev/a"]
        assert [(vg.vg, vg.size) for vg in await disks.list_lvm()] == [("pve", 5)]


class TestPoolsAndStorage:
    async def test_pool(self, server, proxmox):
        pools = PoolManager(proxmox)
        await pools.remove_vm_from_pool("p", 100)
        await pools.update_pool("p", comment="c", vms="101", delete_vms="102")
        assert sent(server) == [
            ("PUT", "/pools/p", {"vms": "100", "delete": "1"}),
            ("PUT", "/pools/p", {"comment": "c", "vms": "101"}),
            ("PUT", "/pools/p", {"vms": "102", "delete": "1"}),
        ]

    async def test_members(self, server, proxmox):
        members = [{"id": "qemu/1", "type": "qemu", "vmid": 1}, {"id": "s", "type": "storage"}]
        server.on("GET", "/pools/p", {"members": members})
        result = await PoolManager(proxmox).get_pool_members("p")
        assert [m.id for m in result["vms"] + result["storage"]] == ["qemu/1", "s"]

    @pytest.mark.parametrize(
        ("options", "expected"),
        [
            ({"maxfiles": 3}, "keep-last=3"),
            ({"maxfiles": 0}, "keep-all=1"),
            ({"maxfiles": 3, "prune_backups": "keep-daily=7"}, "keep-daily=7"),
        ],
    )
    async def test_maxfiles(self, server, proxmox, options, expected):
        """Removed in Proxmox VE 8."""
        storage = StorageManager(proxmox)
        await storage.create_dir_storage("s", "/mnt", **options)
        await storage.update_storage("s", **options)
        assert [form["prune-backups"] for _, _, form in sent(server)] == [expected] * 2


class TestTasks:
    TASK = f"/nodes/n1/tasks/{UPID}"

    def set_log(self, server, count):
        def answer(request):
            start, limit = (int(request.query[k][0]) for k in ("start", "limit"))
            lines = [{"n": n + 1, "t": f"line {n + 1}"} for n in range(count)][
                start : start + limit
            ]
            return lines or [{"n": 1, "t": "no content"}]

        server.on("GET", f"{self.TASK}/log", answer)

    async def test_failure(self, server, proxmox):
        self.set_log(server, 1200)
        server.on("GET", f"{self.TASK}/status", {"status": "stopped", "exitstatus": "no space"})
        with pytest.raises(RuntimeError, match=r"no space'.*line 1196\n(.*\n)*line 1200$"):
            await TasksHelper(proxmox).wait_for_task(UPID)

    async def test_warnings(self, server, proxmox):
        server.on("GET", f"{self.TASK}/status", {"status": "stopped", "exitstatus": "WARNINGS: 1"})
        task = await TasksHelper(proxmox).wait_for_task(UPID)
        assert (task.is_successful, task.is_error) == (True, False)

    async def test_stream(self, server, proxmox):
        """All the lines, once each, even for a long log or before its first line."""
        self.set_log(server, 0)
        running = {"status": "running"}
        counts = iter([0, 5, 2500])

        def status(request):
            count = next(counts)
            self.set_log(server, count)
            return running if count < 2500 else {"status": "stopped", "exitstatus": "OK"}

        server.on("GET", f"{self.TASK}/status", status)
        lines = []
        await TasksHelper(proxmox).stream_task_log(UPID, callback=lines.append, poll_interval=0.01)
        assert lines == [f"line {n + 1}" for n in range(2500)]

    async def test_cluster_tasks(self, server, proxmox):
        statuses = ["OK", "no space", None, "WARNINGS: 2", "killed"]
        server.on(
            "GET", "/cluster/tasks", [{"upid": str(i), "status": s} for i, s in enumerate(statuses)]
        )
        tasks = TasksHelper(proxmox)
        assert [t.upid for t in await tasks.get_failed_tasks()] == ["1", "4"]
        assert [t.upid for t in await tasks.get_failed_tasks(limit=1)] == ["1"]
        assert [t.upid for t in await tasks.get_active_tasks()] == ["2"]
        assert server.received()[0].query == {}

    async def test_active_tasks_of_a_node(self, server, proxmox):
        server.on("GET", "/nodes/n1/tasks", [{"upid": UPID, "status": "RUNNING"}])
        assert len(await TasksHelper(proxmox).get_active_tasks("n1")) == 1
        assert server.received()[0].query == {"source": ["active"]}

    def test_parse_upid(self, proxmox):
        pbs = "UPID:n1:00000270:000001A5:00000003:619480BA:verify:store:root@pam:"
        parsed = TasksHelper(proxmox).parse_upid(pbs)
        assert (parsed["task_id"], parsed["starttime"]) == ("00000003", "619480BA")
        assert (parsed["type"], parsed["id"], parsed["user"]) == ("verify", "store", "root@pam")


async def test_errors_are_kept(server, proxmox):
    server.on("GET", "/access/users/u@pve", error(500, "no such user"))
    with pytest.raises(Exception, match="no such user"):
        await AccessManager(proxmox).get_user("u@pve")
