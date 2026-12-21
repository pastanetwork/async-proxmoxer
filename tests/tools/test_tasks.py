import asyncio
import time

import pytest

from proxmoxer import TaskError
from proxmoxer import TimeoutError as ProxmoxTimeoutError
from proxmoxer.tools import Tasks

from ..fake_proxmox import DROP, error

UPID = "UPID:node1:000FF1FD:10F9374C:630D702C:vzdump:110:root@pam:"
TASK = f"/nodes/node1/tasks/{UPID}"
RUNNING = {"upid": UPID, "status": "running"}


def stopped(exit_status):
    return {"upid": UPID, "status": "stopped", "exitstatus": exit_status}


class TestWaitForTask:
    async def test_success(self, server, proxmox):
        server.on("GET", f"{TASK}/status", RUNNING, RUNNING, stopped("OK"))
        result = await Tasks.wait_for_task(proxmox, UPID, polling_interval=0.01)
        assert result == stopped("OK")
        assert len(server.received()) == 3

    async def test_warnings_are_not_a_failure(self, server, proxmox):
        server.on("GET", f"{TASK}/status", stopped("WARNINGS: 1"))
        result = await Tasks.wait_for_task(proxmox, UPID)
        assert result["exitstatus"] == "WARNINGS: 1"

    async def test_failure_is_reported_at_once(self, server, proxmox):
        server.on("GET", f"{TASK}/status", stopped("interrupted by signal"))
        start = time.monotonic()

        with pytest.raises(TaskError, match="interrupted by signal") as exc_info:
            await Tasks.wait_for_task(proxmox, UPID)

        assert exc_info.value.upid == UPID
        assert exc_info.value.task_status == "interrupted by signal"
        assert len(server.received()) == 1
        assert time.monotonic() - start < 1

    async def test_timeout(self, server, proxmox):
        server.on("GET", f"{TASK}/status", RUNNING)
        start = time.monotonic()
        with pytest.raises(ProxmoxTimeoutError):
            await Tasks.wait_for_task(proxmox, UPID, timeout=0.2, polling_interval=60)
        assert time.monotonic() - start < 2

    async def test_lost_connection(self, server, proxmox):
        server.on("GET", f"{TASK}/status", DROP, stopped("OK"))
        assert await Tasks.wait_for_task(proxmox, UPID) == stopped("OK")


class TestWaitForMultipleTasks:
    OTHER = UPID.replace("110", "111")

    async def test_results(self, server, proxmox):
        server.on("GET", f"{TASK}/status", stopped("OK"))
        server.on("GET", f"/nodes/node1/tasks/{self.OTHER}/status", stopped("failed"))

        results = await Tasks.wait_for_multiple_tasks(proxmox, [UPID, self.OTHER])

        assert results[UPID] == stopped("OK")
        assert isinstance(results[self.OTHER], TaskError)

    async def test_fail_fast_stops_waiting(self, server, proxmox):
        server.on("GET", f"{TASK}/status", RUNNING)
        server.on("GET", f"/nodes/node1/tasks/{self.OTHER}/status", stopped("failed"))

        with pytest.raises(TaskError):
            await Tasks.wait_for_multiple_tasks(
                proxmox, [UPID, self.OTHER], polling_interval=0.05, fail_fast=True
            )

        await asyncio.sleep(0.1)
        count = len(server.requests)
        await asyncio.sleep(0.2)
        assert len(server.requests) == count


class TestDecodeUpid:
    @pytest.mark.parametrize(
        ("upid", "expected"),
        [
            (
                "UPID:node:000CFC5C:03E8D0C3:6194806C:aptupdate::root@pam:",
                {"pid": 851036, "type": "aptupdate", "id": "", "comment": None},
            ),
            (
                "UPID:node:000CFFFA:03E8EF53:619480BA:vzdump:103:root@pam!token:local",
                {"pid": 851962, "id": "103", "user": "root@pam", "comment": "local"},
            ),
            # Proxmox Backup Server
            (
                "UPID:node:00000270:000001A5:00000003:619480BA:garbage_collection:store:root@pam:",
                {"pstart": 0x1A5, "task_id": 3, "starttime": 0x619480BA, "id": "store"},
            ),
        ],
    )
    def test_valid(self, upid, expected):
        result = Tasks.decode_upid(upid)
        assert result["node"] == "node"
        assert {k: result[k] for k in expected} == expected

    @pytest.mark.parametrize(
        "upid",
        [
            "",
            "UPID:node1:000CFFFA:03E8EF53:619480BA:vzdump:103:root@pam",
            "ASDF:node1:000CFFFA:03E8EF53:619480BA:vzdump:103:root@pam:",
            "UPID:node1:not-hex:03E8EF53:619480BA:vzdump:103:root@pam:",
        ],
    )
    def test_invalid(self, upid):
        with pytest.raises(TaskError):
            Tasks.decode_upid(upid)


class TestDecodeLog:
    @pytest.mark.parametrize(
        ("lines", "expected"),
        [
            ([], ""),
            ([(1, "a"), (2, "b")], "a\nb"),
            ([(3, "c"), (1, "a"), (2, "b")], "a\nb\nc"),
            ([(1, "a"), (3, "c")], "a\n\nc"),
            # Page read with start=500
            ([(501, "a"), (502, "b")], "a\nb"),
        ],
    )
    def test_decode(self, lines, expected):
        assert Tasks.decode_log([{"n": n, "t": t} for n, t in lines]) == expected


async def test_unknown_task(server, proxmox):
    server.on("GET", f"{TASK}/status", error(500, "no such task"))
    with pytest.raises(Exception, match="no such task"):
        await Tasks.wait_for_task(proxmox, UPID)
    assert len(server.requests) == 1
