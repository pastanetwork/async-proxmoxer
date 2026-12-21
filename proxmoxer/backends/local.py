"""
Async local backend for Proxmoxer using asyncio.subprocess.

Runs pvesh (or pmgsh) directly on the Proxmox host.
"""

from __future__ import annotations

__author__ = "Oleg Butovich"
__copyright__ = "(c) Oleg Butovich 2013-2025"
__license__ = "MIT"

import asyncio
import os
import shutil
from typing import IO

from ..exceptions import SSHError
from .command_base import CommandBaseBackend, CommandBaseSession


class LocalSession(CommandBaseSession):
    """
    Async session for local command execution.

    Executes pvesh commands using asyncio.subprocess.
    """

    async def _exec(self, cmd: list[str], *, read_only: bool = False) -> tuple[str, str, int]:
        """
        Run a command on this host.

        Args:
            cmd: Program and arguments
            read_only: Ignored, a local command is never run twice

        Returns:
            (standard output, standard error, exit code)

        Raises:
            SSHError: If command execution fails
        """
        try:
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdin=asyncio.subprocess.DEVNULL,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
        except OSError as e:
            raise SSHError(
                f"Cannot run {cmd[0]}: {e}. The local backend only works on a Proxmox host"
            ) from e

        try:
            stdout, stderr = await asyncio.wait_for(process.communicate(), self.timeout)
        except asyncio.TimeoutError as e:
            raise SSHError(f"Command stopped after {self.timeout}s") from e
        finally:
            if process.returncode is None:
                process.kill()
                await process.wait()

        return (
            stdout.decode("utf-8", errors="replace"),
            stderr.decode("utf-8", errors="replace"),
            process.returncode or 0,
        )

    async def upload_file_obj(self, file_obj: IO[bytes], remote_path: str) -> None:
        """
        Copy a file object to a path of this host.

        Args:
            file_obj: File object opened in binary mode
            remote_path: Path of the file to create
        """

        def copy() -> None:
            flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
            with os.fdopen(os.open(remote_path, flags, 0o600), "wb") as dest:
                shutil.copyfileobj(file_obj, dest)

        try:
            await asyncio.to_thread(copy)
        except OSError as e:
            raise SSHError(f"Failed to copy the file: {e}") from e


class Backend(CommandBaseBackend):
    """
    Async local backend for Proxmox API.

    Executes commands directly on the Proxmox host using pvesh.
    """

    name = "local"

    def __init__(
        self,
        *,
        service: str = "PVE",
        timeout: float = 30.0,
        sudo: bool = False,
    ) -> None:
        """
        Initialize local backend.

        Args:
            service: Service type (PVE, PMG)
            timeout: Command timeout in seconds
            sudo: Run the commands with sudo (which must not ask for a password)
        """
        self.check_service(service)
        super().__init__(
            LocalSession(service, timeout=timeout, sudo=sudo),
            target="localhost",
        )


__all__ = ["Backend", "LocalSession"]
