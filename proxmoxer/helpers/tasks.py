"""
Task management helpers for Proxmoxer.

Provides high-level async API for tracking and waiting for Proxmox tasks
(asynchronous operations identified by UPID).
"""

from __future__ import annotations

import asyncio
import logging
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from ..tools.tasks import is_success
from ..types import ResponseData
from ._utils import StrEnum

logger = logging.getLogger(__name__)

LOG_PAGE_SIZE = 1000


class TaskStatus(StrEnum):
    """Task status."""

    RUNNING = "running"
    STOPPED = "stopped"
    OK = "OK"
    ERROR = "error"


@dataclass
class Task:
    """Proxmox task information."""

    upid: str
    node: str
    pid: int
    pstart: int
    starttime: int
    type: str
    status: str | None = None
    exitstatus: str | None = None
    user: str | None = None
    id: str | None = None
    endtime: int | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Task:
        """Create Task from API response."""
        status = data.get("status")
        exitstatus = data.get("exitstatus")
        # The lists of tasks give the exit status of the finished ones as their status
        if exitstatus is None and (status or "running").lower() not in ("running", "stopped"):
            exitstatus = status

        return cls(
            upid=data.get("upid", ""),
            node=data.get("node", ""),
            pid=data.get("pid", 0),
            pstart=data.get("pstart", 0),
            starttime=data.get("starttime", 0),
            type=data.get("type", ""),
            status=status,
            exitstatus=exitstatus,
            user=data.get("user"),
            id=data.get("id"),
            endtime=data.get("endtime"),
        )

    @property
    def is_running(self) -> bool:
        """Check if task is still running."""
        return (self.status or "running").lower() == "running"

    @property
    def is_successful(self) -> bool:
        """Check if task completed successfully, even with warnings."""
        return is_success(self.exitstatus)

    @property
    def is_error(self) -> bool:
        """Check if task ended with error."""
        return bool(self.exitstatus) and not self.is_successful


class TasksHelper:
    """
    High-level helper for managing Proxmox tasks.

    Provides methods for tracking, waiting, and monitoring asynchronous
    operations (tasks) in Proxmox, identified by UPID.

    Example:
        >>> tasks = TasksHelper(proxmox)
        >>> upid = await proxmox.nodes("node1").qemu(100).status.start.post()
        >>> task = await tasks.wait_for_task(upid)
        >>> if task.is_successful:
        ...     print("VM started successfully")
        ...
        >>> # Or with callback for progress
        >>> await tasks.wait_for_task(upid, on_progress=lambda task: print(task.status))
    """

    def __init__(self, proxmox: Any):
        """
        Initialize TasksHelper.

        Args:
            proxmox: Proxmoxer instance
        """
        self.proxmox = proxmox

    def parse_upid(self, upid: str) -> dict[str, str]:
        """
        Parse UPID into components.

        UPID format: UPID:node:pid:pstart:starttime:type:id:user@realm:
        Proxmox Backup Server adds a task_id after pstart.

        Args:
            upid: Task UPID string

        Returns:
            Dict with parsed components
        """
        parts = upid.split(":")
        if len(parts) < 8 or parts[0] != "UPID":
            raise ValueError(f"Invalid UPID format: {upid}")

        task_id = [parts.pop(4)] if len(parts) == 10 else []

        return {
            "node": parts[1],
            "pid": parts[2],
            "pstart": parts[3],
            "starttime": parts[4],
            "type": parts[5],
            "id": parts[6],
            "user": parts[7],
            **({"task_id": task_id[0]} if task_id else {}),
        }

    async def get_task_status(self, upid: str, node: str | None = None) -> Task:
        """
        Get task status.

        Args:
            upid: Task UPID
            node: Node name (auto-detected from UPID if not provided)

        Returns:
            Task object
        """
        if not node:
            parsed = self.parse_upid(upid)
            node = parsed["node"]

        data: ResponseData = await self.proxmox.nodes(node).tasks(upid).status.get()
        data["upid"] = upid
        data["node"] = node
        return Task.from_dict(data)

    async def get_task_log(
        self,
        upid: str,
        node: str | None = None,
        start: int = 0,
        limit: int = 50,
    ) -> list[dict[str, Any]]:
        """
        Get task log.

        Args:
            upid: Task UPID
            node: Node name (auto-detected if not provided)
            start: Start line
            limit: Number of lines

        Returns:
            List of log entries
        """
        if not node:
            parsed = self.parse_upid(upid)
            node = parsed["node"]

        return await self.proxmox.nodes(node).tasks(upid).log.get(start=start, limit=limit)

    async def _read_log(self, upid: str, node: str, start: int = 0) -> list[str]:
        """Read all the lines that a log has now, from a line to the last one."""
        lines: list[str] = []
        while True:
            page = await self.get_task_log(
                upid, node, start=start + len(lines), limit=LOG_PAGE_SIZE
            )
            # What Proxmox answers when there is no line yet
            if len(page) == 1 and page[0].get("t") == "no content":
                return lines
            lines += [entry.get("t", "") for entry in page]
            if len(page) < LOG_PAGE_SIZE:
                return lines

    async def stop_task(self, upid: str, node: str | None = None) -> None:
        """
        Stop a running task.

        Args:
            upid: Task UPID
            node: Node name (auto-detected if not provided)
        """
        if not node:
            parsed = self.parse_upid(upid)
            node = parsed["node"]

        await self.proxmox.nodes(node).tasks(upid).delete()

    async def wait_for_task(
        self,
        upid: str,
        node: str | None = None,
        timeout: float | None = None,
        poll_interval: float = 1.0,
        on_progress: Callable[[Task], None] | None = None,
    ) -> Task:
        """
        Wait for a task to complete.

        Args:
            upid: Task UPID
            node: Node name (auto-detected if not provided)
            timeout: Timeout in seconds (None for no timeout)
            poll_interval: Polling interval in seconds
            on_progress: Optional callback called on each poll with Task object

        Returns:
            Completed Task object

        Raises:
            asyncio.TimeoutError: If timeout is reached
            RuntimeError: If task fails
        """
        if not node:
            parsed = self.parse_upid(upid)
            node = parsed["node"]

        start_time = asyncio.get_event_loop().time()

        while True:
            task = await self.get_task_status(upid, node)

            if on_progress:
                on_progress(task)

            if not task.is_running:
                if task.is_error:
                    message = f"Task {upid} failed with status '{task.exitstatus}'"
                    # Get last few log lines for error context
                    try:
                        log = await self._read_log(upid, node)
                    except Exception as e:
                        raise RuntimeError(message) from e
                    raise RuntimeError(": ".join([message, "\n".join(log[-5:])]))
                return task

            if timeout is not None:
                elapsed = asyncio.get_event_loop().time() - start_time
                if elapsed >= timeout:
                    raise asyncio.TimeoutError(
                        f"Task {upid} did not complete within {timeout} seconds"
                    )

            await asyncio.sleep(poll_interval)

    async def wait_for_tasks(
        self,
        upids: list[str],
        timeout: float | None = None,
        poll_interval: float = 1.0,
        raise_on_error: bool = True,
    ) -> list[Task]:
        """
        Wait for multiple tasks to complete.

        Args:
            upids: List of task UPIDs
            timeout: Timeout in seconds (None for no timeout)
            poll_interval: Polling interval in seconds
            raise_on_error: Raise exception if any task fails

        Returns:
            List of completed Task objects

        Raises:
            asyncio.TimeoutError: If timeout is reached
            RuntimeError: If any task fails and raise_on_error is True
        """
        waits = [
            asyncio.ensure_future(
                self.wait_for_task(upid, timeout=timeout, poll_interval=poll_interval)
            )
            for upid in upids
        ]
        try:
            tasks = await asyncio.gather(*waits, return_exceptions=not raise_on_error)
        finally:
            # gather() lets the others run when one of them fails
            for wait in waits:
                wait.cancel()

        if not raise_on_error:
            # Filter out exceptions
            return [t for t in tasks if isinstance(t, Task)]

        return tasks

    async def get_task_result(
        self,
        upid: str,
        node: str | None = None,
        timeout: float | None = None,
        poll_interval: float = 1.0,
    ) -> Any:
        """
        Wait for task and return its result.

        This is a convenience method that waits for completion
        and returns the task object if successful.

        Args:
            upid: Task UPID
            node: Node name
            timeout: Timeout in seconds
            poll_interval: Polling interval

        Returns:
            Task object if successful

        Raises:
            asyncio.TimeoutError: If timeout is reached
            RuntimeError: If task fails
        """
        task = await self.wait_for_task(
            upid, node=node, timeout=timeout, poll_interval=poll_interval
        )
        return task

    async def stream_task_log(
        self,
        upid: str,
        node: str | None = None,
        callback: Callable[[str], None] | None = None,
        poll_interval: float = 0.5,
    ) -> None:
        """
        Stream task log in real-time until task completes.

        Args:
            upid: Task UPID
            node: Node name
            callback: Callback function for each new log line
            poll_interval: Polling interval in seconds
        """
        if not node:
            parsed = self.parse_upid(upid)
            node = parsed["node"]

        start = 0
        while True:
            task = await self.get_task_status(upid, node)

            # Get new log lines: read after the status, so none is missing at the end
            for line in await self._read_log(upid, node, start):
                if callback:
                    callback(line)
                else:
                    print(line)
                start += 1

            if not task.is_running:
                break

            await asyncio.sleep(poll_interval)

    async def list_node_tasks(
        self,
        node: str,
        vmid: int | None = None,
        errors: bool = False,
        limit: int | None = None,
        start: int | None = None,
        source: str | None = None,
    ) -> list[Task]:
        """
        List tasks on a node.

        Args:
            node: Node name
            vmid: Filter by VM ID
            errors: Only show tasks with errors
            limit: Limit number of results
            start: Start at specific offset
            source: Which tasks to list: archive (the finished ones, default), active or all

        Returns:
            List of Task objects
        """
        params = {}
        if vmid:
            params["vmid"] = vmid
        if errors:
            params["errors"] = 1
        if limit:
            params["limit"] = limit
        if start:
            params["start"] = start
        if source:
            params["source"] = source

        data: ResponseData = await self.proxmox.nodes(node).tasks.get(**params)
        return [Task.from_dict(t) for t in data]

    async def list_cluster_tasks(
        self,
        errors: bool = False,
        limit: int | None = None,
    ) -> list[Task]:
        """
        List tasks across entire cluster.

        Args:
            errors: Only show tasks with errors
            limit: Limit number of results

        Returns:
            List of Task objects
        """
        # This endpoint has no filter, it only knows the recent tasks
        data: ResponseData = await self.proxmox.cluster.tasks.get()
        tasks = [Task.from_dict(t) for t in data]
        return [t for t in tasks if t.is_error or not errors][:limit]

    async def get_active_tasks(self, node: str | None = None) -> list[Task]:
        """
        Get currently running tasks.

        Args:
            node: Node name (None for cluster-wide)

        Returns:
            List of running Task objects
        """
        if node:
            tasks = await self.list_node_tasks(node, source="active")
        else:
            tasks = await self.list_cluster_tasks()

        return [t for t in tasks if t.is_running]

    async def get_failed_tasks(self, node: str | None = None, limit: int = 50) -> list[Task]:
        """
        Get recently failed tasks.

        Args:
            node: Node name (None for cluster-wide)
            limit: Maximum number of tasks to return

        Returns:
            List of failed Task objects
        """
        if node:
            tasks = await self.list_node_tasks(node, errors=True, limit=limit)
        else:
            tasks = await self.list_cluster_tasks(errors=True, limit=limit)

        return tasks
