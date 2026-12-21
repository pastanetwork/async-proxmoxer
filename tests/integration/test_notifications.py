"""Notification endpoints and matchers."""

from base64 import b64decode

import pytest

from proxmoxer.helpers import NotificationManager

pytestmark = pytest.mark.integration


@pytest.fixture
def notifications(api):
    return NotificationManager(api)


async def test_webhook(notifications, name):
    body = '{"title": "{{ title }}", "token": "{{ secrets.token }}"}'
    await notifications.create_webhook_endpoint(
        name,
        "https://example.com/hook",
        header=["Content-Type: application/json", "X-Token: {{ secrets.token }}"],
        body=body,
        secret="token: s3cret",
        comment="ci",
    )
    try:
        config = await notifications.get_endpoint(name)
        headers = dict(
            (header.split(",")[0].removeprefix("name="), header.split("value=")[1])
            for header in config["header"]
        )

        # Proxmox keeps the templates encoded, as the helper sent them
        assert b64decode(config["body"]).decode() == body
        assert {k: b64decode(v).decode() for k, v in headers.items()} == {
            "Content-Type": "application/json",
            "X-Token": "{{ secrets.token }}",
        }
        # It never gives the value of a secret back
        assert config["secret"] == ["name=token"]
        assert (config["method"], config["comment"]) == ("post", "ci")
    finally:
        await notifications.delete_endpoint(name, "webhook")


async def test_smtp(notifications, name):
    await notifications.create_smtp_endpoint(
        name,
        "smtp.example.com",
        mailto=["admin@example.com"],
        from_address="pve@example.com",
        username="user",
        password="secret",
    )
    try:
        config = await notifications.get_endpoint(name)
        assert (config["server"], config["from-address"], config["mailto"]) == (
            "smtp.example.com",
            "pve@example.com",
            ["admin@example.com"],
        )
        assert "password" not in config

        await notifications.update_smtp_endpoint(name, port=2525, comment="changed")
        config = await notifications.get_endpoint(name)
        assert (config["port"], config["comment"]) == (2525, "changed")
    finally:
        await notifications.delete_endpoint(name, "smtp")


async def test_other_endpoints(notifications, name):
    await notifications.create_sendmail_endpoint(f"{name}s", mailto_user=["root@pam"])
    await notifications.create_gotify_endpoint(f"{name}g", "https://gotify.example.com", "token")
    try:
        endpoints = {e.name: e.type for e in await notifications.list_endpoints()}
        assert (endpoints[f"{name}s"], endpoints[f"{name}g"]) == ("sendmail", "gotify")
        assert (await notifications.get_endpoint(f"{name}s"))["mailto-user"] == ["root@pam"]
    finally:
        await notifications.delete_endpoint(f"{name}s", "sendmail")
        await notifications.delete_endpoint(f"{name}g", "gotify")


async def test_matcher(notifications, name):
    await notifications.create_sendmail_endpoint(name, mailto_user=["root@pam"])
    try:
        await notifications.create_matcher(
            f"{name}m",
            target=[name],
            match_severity=["error", "warning"],
            match_field=["exact:type=vzdump"],
        )
        matcher = await notifications.get_matcher(f"{name}m")
        assert (matcher.target, matcher.mode, matcher.match_severity, matcher.match_field) == (
            [name],
            "all",
            ["error", "warning"],
            ["exact:type=vzdump"],
        )
        assert name in [target.name for target in await notifications.list_targets()]

        await notifications.update_matcher(f"{name}m", mode="any", comment="changed")
        matcher = await notifications.get_matcher(f"{name}m")
        assert (matcher.mode, matcher.comment) == ("any", "changed")

        await notifications.delete_matcher(f"{name}m")
        assert f"{name}m" not in [m.name for m in await notifications.list_matchers()]
    finally:
        await notifications.delete_endpoint(name, "sendmail")
