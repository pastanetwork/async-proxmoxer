"""Users, groups, roles and permissions."""

import pytest

from proxmoxer import ResourceException
from proxmoxer.helpers import AccessManager

from .conftest import connect

pytestmark = pytest.mark.integration


@pytest.fixture
def access(api):
    return AccessManager(api)


async def test_users_and_groups(access, name):
    user = f"{name}@pve"
    await access.create_group(name, comment="ci")
    try:
        await access.create_user(
            user,
            password="first-password",
            email="ci@example.com",
            firstname="Ci",
            groups=[name],
            comment="ci",
        )
        try:
            created = await access.get_user(user)
            assert (created.email, created.firstname, created.groups, created.enable) == (
                "ci@example.com",
                "Ci",
                [name],
                True,
            )
            assert user in (await access.get_group(name)).users

            await access.update_user(user, lastname="Test", enable=False)
            changed = await access.get_user(user)
            assert (changed.lastname, changed.enable) == ("Test", False)

            await access.update_user(user, enable=True)
            await access.set_password(user, "second-password")
            async with await connect(user=user, password="second-password") as as_user:
                assert await as_user.version.get()
        finally:
            await access.delete_user(user)
    finally:
        await access.delete_group(name)

    assert user not in [u.userid for u in await access.list_users()]
    assert name not in [g.groupid for g in await access.list_groups()]


async def test_role_and_permissions(access, vm, name):
    user, path = f"{name}@pve", f"/vms/{vm.vmid}"
    await access.create_user(user)
    await access.create_role(name, privs=["VM.Audit"])
    try:
        await access.update_role(name, privs=["VM.Console"], append=True)
        assert set((await access.get_role(name)).privs) == {"VM.Audit", "VM.Console"}

        await access.update_acl(path, [name], users=[user])
        acls = [(a.path, a.roleid, a.ugid) for a in await access.list_acls()]
        assert (path, name, user) in acls
        permissions = await access.get_permissions(userid=user, path=path)
        assert {"VM.Audit", "VM.Console"} <= set(permissions[path])

        await access.update_acl(path, [name], users=[user], delete=True)
        assert (path, name, user) not in [
            (a.path, a.roleid, a.ugid) for a in await access.list_acls()
        ]
    finally:
        await access.delete_user(user)
        await access.delete_role(name)

    with pytest.raises(ResourceException):
        await access.get_role(name)


async def test_tokens(access, name):
    await access.create_token("root@pam", name, comment="ci", privsep=True)
    try:
        await access.update_token("root@pam", name, comment="changed", privsep=False)
        tokens = {t.tokenid: t for t in await access.list_tokens("root@pam")}
        assert (tokens[name].comment, tokens[name].privsep) == ("changed", False)
    finally:
        await access.delete_token("root@pam", name)
