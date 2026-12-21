"""Upload of a file to a storage."""

import os

import pytest

from proxmoxer.tools import Files, Tasks

pytestmark = pytest.mark.integration


async def test_upload(api, vm, tmp_path, name):
    iso = tmp_path / f"{name}.iso"
    iso.write_bytes(os.urandom(3 * 1024 * 1024 + 1))
    storage = api.nodes(vm.node).storage("local")
    volid = f"local:iso/{iso.name}"

    status = await Files(api, vm.node, "local").upload_local_file_to_storage(iso)
    try:
        assert status["exitstatus"] == "OK"
        sizes = {item["volid"]: item["size"] for item in await storage.content.get(content="iso")}
        assert sizes[volid] == iso.stat().st_size
    finally:
        upid = await storage.content(volid).delete()
        if upid:
            await Tasks.wait_for_task(api, upid)

    assert volid not in [item["volid"] for item in await storage.content.get(content="iso")]
