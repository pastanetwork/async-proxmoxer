"""Logins, errors and tasks."""

import base64
import os

import pytest

from proxmoxer import AuthenticationError, ProxmoxAPI, ResourceException
from proxmoxer.helpers import AccessManager
from proxmoxer.tools import Tasks

from .conftest import HOST, PASSWORD, connect, totp

pytestmark = pytest.mark.integration


async def test_version(api):
    version = await api.version.get()

    assert version["version"].startswith(version["release"])


async def test_wrong_password():
    with pytest.raises(AuthenticationError):
        await connect(password=PASSWORD + "-wrong")


async def test_ticket_is_renewed(api):
    auth = api._backend.auth
    auth.birth_time -= auth.renew_age
    renewal = auth.birth_time

    await api.version.get()

    assert auth.birth_time > renewal


async def test_expired_ticket_is_replaced_with_the_password(api):
    auth = api._backend.auth
    auth.birth_time -= auth.renew_age
    auth.pve_auth_ticket = "PVE:root@pam:00000000::expired"

    await api.version.get()

    assert auth.pve_auth_ticket.startswith("PVE:root@pam:")
    assert not auth.pve_auth_ticket.endswith("::expired")


async def test_api_token(api, name):
    access = AccessManager(api)
    token = await access.create_token("root@pam", name, privsep=False)
    try:
        async with await ProxmoxAPI.create(
            HOST,
            user="root@pam",
            token_name=name,
            token_value=token["value"],
            verify_ssl=False,
        ) as with_token:
            assert await with_token.nodes.get()
            # A write, without the CSRF token that only tickets need
            await with_token.cluster.firewall.aliases.post(name=name, cidr="192.0.2.1")
            await with_token.cluster.firewall.aliases(name).delete()
    finally:
        await access.delete_token("root@pam", name)


async def test_two_factors(api, name):
    user, password = f"{name}@pve", base64.b32encode(os.urandom(10)).decode()
    secret = base64.b32encode(os.urandom(20)).decode()
    await api.access.users.post(userid=user, password=password)
    try:
        await api.access.tfa(user).post(
            type="totp",
            totp=f"otpauth://totp/ci:{user}?secret={secret}&issuer=ci",
            value=totp(secret),
            password=PASSWORD,
            description="ci",
        )

        with pytest.raises(AuthenticationError, match="missing Two Factor"):
            await connect(user=user, password=password)

        async with await connect(user=user, password=password, otp=totp(secret)) as with_otp:
            assert await with_otp.version.get()
    finally:
        await api.access.users(user).delete()


async def test_missing_resource(api, vm):
    with pytest.raises(ResourceException) as exc_info:
        await api.nodes(vm.node).qemu(999_999_999).config.get()

    error = exc_info.value
    assert error.status_code == 500
    assert error.message == f"Internal Server Error: {error.content}"
    assert "does not exist" in error.content


async def test_invalid_parameter(api, name):
    with pytest.raises(ResourceException) as exc_info:
        await api.cluster.firewall.aliases.post(name=name, cidr="not-an-address")

    assert exc_info.value.status_code == 400
    assert "cidr" in exc_info.value.errors


async def test_task(api, vm):
    upid = Tasks.decode_upid(vm.upid)
    status = await Tasks.get_task_status(api, vm.upid)
    log = await Tasks.get_task_log(api, vm.upid)

    assert (upid["node"], upid["type"], upid["id"]) == (vm.node, "qmcreate", str(vm.vmid))
    assert status["exitstatus"] == "OK"
    assert log.splitlines()[-1] == "TASK OK"
