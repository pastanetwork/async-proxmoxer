"""
Tests against a real Proxmox VE, skipped unless PROXMOX_TEST_HOST is set.

They create and delete users, tokens, firewall objects, a virtual machine and a file: only
run them against a throwaway Proxmox, such as the container of the CI.

    docker run -d --privileged --hostname pve -e PASSWORD=secret -e REQUIRE_KVM=N \\
        -p 8006:8006 dockurr/proxmox:9.3.1
    PROXMOX_TEST_HOST=127.0.0.1 PROXMOX_TEST_PASSWORD=secret pytest tests/integration --no-cov

PROXMOX_TEST_HOST can hold a port. The SSH tests also need PROXMOX_TEST_SSH_KEY, a private
key that root accepts, and can take PROXMOX_TEST_SSH_PORT and PROXMOX_TEST_SSH_KNOWN_HOSTS.
The tests of the local backend only run on the Proxmox host, with PROXMOX_TEST_LOCAL=1.
"""

import asyncio
import base64
import hashlib
import hmac
import os
import struct
import time
import uuid
from dataclasses import dataclass
from pathlib import Path

import pytest
import pytest_asyncio
from pytest_asyncio import is_async_test

from proxmoxer import ProxmoxAPI, ResourceException
from proxmoxer.tools import Tasks

HOST = os.environ.get("PROXMOX_TEST_HOST", "")
PASSWORD = os.environ.get("PROXMOX_TEST_PASSWORD", "")

# Virtual machine created for the tests, never started
VMID = 9900


@dataclass
class TestVM:
    """Virtual machine created for the tests."""

    __test__ = False

    node: str
    vmid: int
    upid: str


async def connect(**options):
    """Connect as root@pam with the password."""
    options = {"user": "root@pam", "password": PASSWORD, **options}
    return await ProxmoxAPI.create(HOST, verify_ssl=False, **options)


def totp(secret: str) -> str:
    """Current code of a time-based One-Time Password (RFC 6238)."""
    counter = struct.pack(">Q", int(time.time() // 30))
    digest = hmac.new(base64.b32decode(secret), counter, hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    value = struct.unpack(">I", digest[offset : offset + 4])[0] & 0x7FFFFFFF
    return f"{value % 1_000_000:06d}"


def pytest_collection_modifyitems(items):
    """
    Run these tests in one event loop.

    Closing the loop after each test can cut off a TLS connection that is still closing:
    Windows then reports its socket as never closed.
    """
    marker = pytest.mark.asyncio(loop_scope="session")
    for item in items:
        if is_async_test(item) and Path(__file__).parent in item.path.parents:
            item.add_marker(marker, append=False)


@pytest.fixture(scope="session", autouse=True)
def _real_proxmox():
    if not HOST:
        pytest.skip("PROXMOX_TEST_HOST is not set")


@pytest_asyncio.fixture(loop_scope="session")
async def api():
    """ProxmoxAPI connected with the password of root@pam."""
    async with await connect() as connected:
        yield connected


@pytest.fixture
def name():
    """Name that no object has yet."""
    return f"ci{uuid.uuid4().hex[:8]}"


@pytest_asyncio.fixture(scope="session", loop_scope="session")
async def vm(_real_proxmox):
    """Virtual machine created once for all the tests, and deleted after them."""
    async with await connect() as api:
        node = (await api.nodes.get())[0]["node"]
        try:
            await api.nodes(node).qemu(VMID).config.get()
        except ResourceException:
            pass
        else:
            # Never delete a machine that the tests did not create
            pytest.fail(f"VM {VMID} already exists on {node}")
        upid = await api.nodes(node).qemu.post(vmid=VMID, name="ci", memory=512)
        await Tasks.wait_for_task(api, upid, timeout=120)

    yield TestVM(node, VMID, upid)

    async with await connect() as api:
        upid = await api.nodes(node).qemu(VMID).delete()
        await Tasks.wait_for_task(api, upid, timeout=120)
    # Let the last connections close before the loop ends
    await asyncio.sleep(0.25)
