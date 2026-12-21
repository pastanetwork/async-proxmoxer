"""Tests of PVE and of its generated types."""

import json
import re
import subprocess
import sys

import pytest

from api_extraction import create_stub
from api_extraction.conformity import SPEC_PATH
from proxmoxer import PVE, ProxmoxAPI

SAMPLE = """\
from typing import Any

from proxmoxer import PVE, ProxmoxAPI
from proxmoxer.helpers import NodeManager


async def main(host: str) -> None:
    async with await PVE.create(host, user="root@pam", password="p", timeout=8.0) as pve:
        node = pve.nodes("n1")
        vm = node.qemu(100)
        upid: str = await vm.migrate.post(target="n2", with_local_disks=True, bwlimit=None)
        disks: list[dict[str, Any]] = await node.disks.list.get()
        info: dict[str, Any] = await vm.agent.get_osinfo.get()
        await vm.config.put(cores=2, net0="virtio,bridge=vmbr0")
        await vm.config.set(cores=2, onboot=1)
        await node.vzdump.create(vmid=100, prune_backups="keep-last=3")
        with open("a.iso", "rb") as iso:
            await node.storage("local").upload.post(content="iso", filename=iso)
        NodeManager(pve, "n1")

        other: ProxmoxAPI = pve
        await other.nodes("n1").new_path.get(new_parameter=1)

        await vm.migrat.post(target="n2")  # error: attr-defined
        await vm.migrate.post()  # error: call-arg
        await vm.migrate.post(target="n2", with_local_disk=True)  # error: call-arg
        await vm.migrate.post(target="n2", migration_type="none")  # error: arg-type
        await vm.config.put(cores="2")  # error: arg-type
        await vm.config.get().post()  # error: attr-defined
"""


@pytest.fixture(scope="module")
def spec():
    return json.loads(SPEC_PATH.read_text(encoding="utf-8"))


def test_files_are_up_to_date(spec):
    """Otherwise, run api_extraction/extract_and_combine.py."""
    assert create_stub.STUB_PATH.read_text(encoding="utf-8") == create_stub.create_stub(spec)
    names = create_stub.NAMES_PATH.read_text(encoding="utf-8")
    assert names == create_stub.create_names_module(spec)


def test_types(tmp_path):
    path = tmp_path / "sample.py"
    path.write_text(SAMPLE, encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--follow-imports=silent", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )

    errors = re.findall(r"sample\.py:(\d+):.* error: .*\[([a-z-]+)\]", result.stdout)
    expected = [
        (str(number), found.group(1))
        for number, line in enumerate(SAMPLE.splitlines(), 1)
        if (found := re.search(r"# error: (.*)", line))
    ]
    assert errors == expected, result.stdout + result.stderr


class TestNames:
    """The names that contain a dash can be written with an underscore."""

    @pytest.fixture
    async def pve(self, server):
        async with await PVE.create(
            f"127.0.0.1:{server.port}",
            full_token_id="root@pam!test",
            token_value="secret-token",
            verify_ssl=str(server.certificate),
        ) as pve:
            yield pve

    async def test_names(self, server, pve):
        vm = pve.nodes("n1").qemu(100)
        await vm.agent.get_osinfo.get()
        await vm.migrate.post(target="n2", with_local_disks=True, migration_type="secure")
        await vm.remote_migrate.post(target_vmid=5)
        await vm.firewall.log.get(limit=5)

        assert [(r.method, r.path, {**r.query, **r.form}) for r in server.received()] == [
            ("GET", "/nodes/n1/qemu/100/agent/get-osinfo", {}),
            (
                "POST",
                "/nodes/n1/qemu/100/migrate",
                {"target": ["n2"], "with-local-disks": ["1"], "migration_type": ["secure"]},
            ),
            ("POST", "/nodes/n1/qemu/100/remote_migrate", {"target-vmid": ["5"]}),
            ("GET", "/nodes/n1/qemu/100/firewall/log", {"limit": ["5"]}),
        ]

    async def test_original_names(self, server, pve):
        await pve.nodes("n1").qemu(100).agent("get-osinfo").get()
        await pve("nodes/n1/qemu/100/migrate").post(**{"with-local-disks": True})
        await pve.nodes("my_node").get()

        first, second, third = server.received()
        assert first.path == "/nodes/n1/qemu/100/agent/get-osinfo"
        assert second.form == {"with-local-disks": ["1"]}
        assert third.path == "/nodes/my_node"

    async def test_proxmox_api_is_unchanged(self, server, proxmox):
        """Its names have always been sent as they are."""
        assert not isinstance(proxmox, PVE)
        await proxmox.nodes.get_osinfo.post(with_local_disks=True)
        (request,) = server.received()
        assert (request.path, request.form) == ("/nodes/get_osinfo", {"with_local_disks": ["1"]})
