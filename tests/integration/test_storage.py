"""Pools, and a storage in a directory."""

import pytest

from proxmoxer.helpers import PoolManager, StorageManager

pytestmark = pytest.mark.integration


async def test_pool(api, vm, name):
    pools = PoolManager(api)
    await pools.create_pool(name, comment="ci")
    try:
        await pools.add_vm_to_pool(name, vm.vmid)
        await pools.add_storage_to_pool(name, "local")
        members = await pools.get_pool_members(name)
        assert [m.vmid for m in members["vms"]] == [vm.vmid]
        assert [m.storage for m in members["storage"]] == ["local"]

        await pools.update_pool(name, comment="changed")
        assert (await pools.get_pool(name)).comment == "changed"

        await pools.remove_vm_from_pool(name, vm.vmid)
        await pools.remove_storage_from_pool(name, "local")
        assert not (await pools.get_pool(name)).members
    finally:
        await pools.delete_pool(name)

    assert name not in [pool.poolid for pool in await pools.list_pools()]


async def test_directory_storage(api, name):
    storages = StorageManager(api)
    await storages.create_dir_storage(name, f"/tmp/{name}", content=["iso", "vztmpl"])
    try:
        storage = await storages.get_storage(name)
        assert (storage.type, storage.path, set(storage.content.split(","))) == (
            "dir",
            f"/tmp/{name}",
            {"iso", "vztmpl"},
        )

        await storages.update_storage(name, content=["backup"])
        assert (await storages.get_storage(name)).content == "backup"

        await storages.disable_storage(name)
        assert not (await storages.get_storage(name)).enabled
        await storages.enable_storage(name)
        assert (await storages.get_storage(name)).enabled
    finally:
        await storages.delete_storage(name)

    assert name not in [storage.storage for storage in await storages.list_storage()]
