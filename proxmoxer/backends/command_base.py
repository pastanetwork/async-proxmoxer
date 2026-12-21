"""
Common base of the backends that run Proxmox commands (ssh and local).

Turns API requests into pvesh (or pmgsh) command lines and their output into
responses.
"""

from __future__ import annotations

__author__ = "Oleg Butovich"
__copyright__ = "(c) Oleg Butovich 2013-2025"
__license__ = "MIT"

import contextlib
import io
import logging
import platform
import re
import secrets
from shlex import join as shell_join
from shlex import split as shell_split
from typing import Any
from urllib.parse import unquote

from ..core import SERVICES
from ..exceptions import ConfigurationError, SSHError
from ..serializers import JsonSerializer, get_serializer
from .https import split_file

logger = logging.getLogger(__name__)

METHOD_COMMANDS = {
    "POST": "create",
    "PUT": "set",
    "GET": "get",
    "DELETE": "delete",
}


class CommandResponse:
    """Result of a command, with the interface of an HTTP response."""

    def __init__(self, stdout: str, stderr: str, exit_code: int) -> None:
        """
        Initialize response.

        Args:
            stdout: Standard output of the command
            stderr: Standard error of the command
            exit_code: Exit code of the command
        """
        self.status_code = get_status_code(stderr, exit_code)
        self.exit_code = exit_code
        self.content = stdout.encode("utf-8")
        self.text = stdout
        self.reason = "OK" if exit_code == 0 else stderr.strip() or f"exit code {exit_code}"


def get_status_code(stderr: str, exit_code: int) -> int:
    """
    Get the HTTP status that matches the result of a command.

    Only the exit code tells whether the command succeeded: pvesh also writes
    warnings and progress messages to its standard error.

    Args:
        stderr: Standard error of the command, where pvesh writes a line such as
            "403 Permission check failed"
        exit_code: Exit code of the command

    Returns:
        HTTP status code
    """
    if exit_code == 0:
        return 200

    match = re.search(r"^([45]\d\d) [a-zA-Z]", stderr, re.MULTILINE)
    return int(match.group(1)) if match else 500


class CommandBaseSession:
    """
    Base of the sessions that execute API requests as commands.

    Subclasses only have to run a command and to copy a file to the Proxmox host.
    """

    def __init__(
        self,
        service: str = "PVE",
        *,
        timeout: float = 30.0,
        sudo: bool = False,
    ) -> None:
        """
        Initialize command session.

        Args:
            service: Service type (PVE, PMG)
            timeout: Command timeout in seconds
            sudo: Run the commands with sudo (which must not ask for a password)
        """
        self.service = service
        self.timeout = timeout
        self.sudo = sudo
        self.cli_additional_options = SERVICES[service].get("cli_additional_options", [])
        self._closed = False

    async def _exec(self, cmd: list[str], *, read_only: bool = False) -> tuple[str, str, int]:
        """
        Run a command on the Proxmox host.

        Args:
            cmd: Program and arguments, not quoted
            read_only: True if running the command twice is harmless

        Returns:
            (standard output, standard error, exit code)
        """
        raise NotImplementedError()

    async def upload_file_obj(self, file_obj: io.IOBase, remote_path: str) -> None:
        """
        Copy a file object to a path of the Proxmox host.

        Args:
            file_obj: File object opened in binary mode
            remote_path: Path of the file to create
        """
        raise NotImplementedError()

    def build_command(self, method: str, url: str, options: dict[str, Any]) -> list[str]:
        """
        Build the command line of a request.

        Args:
            method: HTTP method
            url: API path
            options: Parameters of the request

        Returns:
            Program and arguments, not quoted
        """
        cmd = [f"{self.service.lower()}sh", METHOD_COMMANDS[method], unquote(url)]

        for key, value in options.items():
            if value is None:
                continue
            # Each item of a list is given as its own option (issue #89)
            for item in value if isinstance(value, (list, tuple)) else [value]:
                cmd += [f"-{key}", str(item)]

        cmd += self.cli_additional_options
        return ["sudo", "-n", *cmd] if self.sudo else cmd

    async def request(
        self,
        method: str,
        url: str,
        *,
        params: dict[str, Any] | None = None,
        data: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> CommandResponse:
        """
        Execute an API request as a command.

        Args:
            method: HTTP method
            url: API path
            params: Query parameters
            data: Request data
            **kwargs: Ignored, for compatibility with the https backend

        Returns:
            CommandResponse object

        Raises:
            SSHError: If the command cannot be executed
        """
        if self._closed:
            raise SSHError("Session is closed")

        method = method.upper()
        options = {**(data or {}), **(params or {})}

        # Split QEMU exec commands into one option per argument (issue #89)
        command = options.get("command")
        if (
            url.endswith("agent/exec")
            and isinstance(command, str)
            and "Windows" not in platform.platform()
        ):
            options["command"] = shell_split(command)

        # Names only: the values can be passwords, tokens or keys
        logger.debug(f"Executing {method} {url} {', '.join(options)}")

        file = split_file(options.get("filename"))
        if file is not None:
            return await self._upload(method, url, options, *file)

        return await self._run(self.build_command(method, url, options), method == "GET")

    async def _run(self, cmd: list[str], read_only: bool) -> CommandResponse:
        """Run a command and wrap its result."""
        response = CommandResponse(*await self._exec(cmd, read_only=read_only))
        if response.exit_code != 0:
            logger.warning(f"Command failed (exit {response.exit_code}): {response.reason}")
        return response

    async def _upload(
        self, method: str, url: str, options: dict[str, Any], filename: str, file_obj: io.IOBase
    ) -> CommandResponse:
        """Copy the file to the host, then let Proxmox move it to its storage."""
        # Proxmox refuses any other name
        remote_path = f"/var/tmp/pveupload-{secrets.token_hex(16)}"  # nosec B108
        options = {**options, "filename": filename, "tmpfilename": remote_path}
        uploaded = False

        try:
            await self.upload_file_obj(file_obj, remote_path)
            response = await self._run(self.build_command(method, url, options), False)
            uploaded = response.exit_code == 0
            return response
        finally:
            if not uploaded:
                with contextlib.suppress(Exception):
                    await self._exec(["rm", "-f", remote_path], read_only=True)

    async def close(self) -> None:
        """Close session."""
        self._closed = True


class CommandBaseBackend:
    """Base of the backends that execute API requests as commands."""

    name = ""

    def __init__(self, session: CommandBaseSession, target: str) -> None:
        """
        Initialize command backend.

        Args:
            session: Session that runs the commands
            target: Description of the host, shown by repr()
        """
        self._session = session
        self.service = session.service
        self.target = target
        # pvesh prints the data itself, without the {"data": ...} of the REST API
        self._serializer = get_serializer(self.name, extract_data_key=False)

    @classmethod
    def check_service(cls, service: str) -> None:
        """
        Check that a service can be used through this backend.

        Args:
            service: Service type

        Raises:
            ConfigurationError: If it cannot
        """
        if service not in SERVICES:
            raise ConfigurationError(f"Unknown service: {service}", option="service", value=service)

        if cls.name not in SERVICES[service]["supported_backends"]:
            raise ConfigurationError(
                f"{service} does not support {cls.name} backend",
                option="backend",
                value=cls.name,
            )

    async def initialize(self) -> None:
        """Initialize backend."""

    def get_session(self) -> Any:
        """Get session object."""
        return self._session

    def get_base_url(self) -> str:
        """Get base URL: pvesh takes the API path alone."""
        return ""

    def get_serializer(self) -> JsonSerializer:
        """Get JSON serializer."""
        return self._serializer

    async def close(self) -> None:
        """Close backend."""
        await self._session.close()


__all__ = [
    "CommandBaseBackend",
    "CommandBaseSession",
    "CommandResponse",
    "get_status_code",
    "shell_join",
]
