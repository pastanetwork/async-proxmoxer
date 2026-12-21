"""
Async SSH backend for Proxmoxer using asyncssh.

Runs pvesh (or pmgsh) on a remote Proxmox host, with connection pooling.
"""

from __future__ import annotations

__author__ = "Oleg Butovich"
__copyright__ = "(c) Oleg Butovich 2013-2025"
__license__ = "MIT"

import asyncio
import logging
from collections.abc import Sequence
from pathlib import Path
from typing import IO, Any

import asyncssh

from ..exceptions import AuthenticationError, SSHError
from ..exceptions import ConnectionError as ProxmoxConnectionError
from ..pool import ConnectionPool
from ..retry import RetryStrategy, retry_call
from .command_base import CommandBaseBackend, CommandBaseSession, shell_join

logger = logging.getLogger(__name__)

RETRY_STRATEGY = RetryStrategy(max_attempts=3, initial_delay=1.0)
UPLOAD_CHUNK_SIZE = 1024 * 1024


class SSHSession(CommandBaseSession):
    """
    Async SSH session with connection pooling.

    Executes pvesh commands on remote Proxmox hosts via SSH.
    """

    def __init__(
        self,
        host: str,
        *,
        port: int = 22,
        user: str = "root",
        password: str | None = None,
        private_key: str | Path | None = None,
        passphrase: str | None = None,
        config_file: str | Path | Sequence[str] | None = None,
        known_hosts: str | Path | None = None,
        verify_host_key: bool = True,
        forward_ssh_agent: bool = False,
        sudo: bool = False,
        service: str = "PVE",
        timeout: float = 30.0,
        connection_pool: ConnectionPool[asyncssh.SSHClientConnection] | None = None,
    ) -> None:
        """
        Initialize SSH session.

        Args:
            host: SSH host
            port: SSH port
            user: SSH username
            password: SSH password (if not using key)
            private_key: Path to private key file
            passphrase: Passphrase of the private key
            config_file: OpenSSH client configuration (default: ~/.ssh/config)
            known_hosts: File of the known host keys (default: ~/.ssh/known_hosts)
            verify_host_key: Refuse a host whose key is not known. False accepts any
                host, including one that intercepts the connection
            forward_ssh_agent: Forward the SSH agent to the host
            sudo: Run the commands with sudo (which must not ask for a password)
            service: Service type (PVE, PMG)
            timeout: Timeout in seconds to connect, then for each command
            connection_pool: Optional connection pool
        """
        super().__init__(service, timeout=timeout, sudo=sudo)
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.private_key = Path(private_key).expanduser() if private_key else None
        self.passphrase = passphrase
        self.config_file = config_file
        self.known_hosts = Path(known_hosts).expanduser() if known_hosts else None
        self.verify_host_key = verify_host_key
        self.forward_ssh_agent = forward_ssh_agent

        # Connection pool (create if not provided)
        self._pool = connection_pool or ConnectionPool(
            max_connections=10,
            max_keepalive=5,
            keepalive_timeout=300.0,
            is_alive=lambda conn: not conn.is_closed(),
        )
        self._own_pool = connection_pool is None  # Track if we own the pool
        self._pool_key = f"{host}:{port}:{user}"

    async def initialize(self) -> None:
        """Initialize session and pool."""
        if self._own_pool:
            await self._pool.start()

    def _connect_options(self) -> dict[str, Any]:
        """Build the options of asyncssh.connect()."""
        options: dict[str, Any] = {
            "host": self.host,
            "port": self.port,
            "username": self.user,
            "agent_forwarding": self.forward_ssh_agent,
            "connect_timeout": self.timeout,
            "login_timeout": self.timeout,
            "keepalive_interval": 30,
        }

        if not self.verify_host_key:
            options["known_hosts"] = None
        elif self.known_hosts:
            options["known_hosts"] = str(self.known_hosts)

        if self.config_file:
            options["config"] = self.config_file

        if self.private_key:
            options["client_keys"] = [str(self.private_key)]
            options["passphrase"] = self.passphrase
        elif self.password:
            options["password"] = self.password
            # Trying every key of the agent first can exceed the attempts allowed
            options["client_keys"] = None

        return options

    async def _create_connection(self) -> asyncssh.SSHClientConnection:
        """
        Create new SSH connection.

        Returns:
            SSH connection object

        Raises:
            AuthenticationError: If the host refuses the credentials
            SSHError: If the key of the host is not trusted
            ProxmoxConnectionError: If connection fails
        """
        logger.debug(f"Connecting to {self.user}@{self.host}:{self.port}")

        try:
            conn = await asyncssh.connect(**self._connect_options())
        except asyncssh.PermissionDenied as e:
            raise AuthenticationError(
                f"SSH authentication failed: {e}", auth_method="ssh", username=self.user
            ) from e
        except asyncssh.HostKeyNotVerifiable as e:
            raise SSHError(
                f"{e}. Add the key of the host to the known_hosts file "
                "(ssh-keyscan), or pass verify_host_key=False to accept any host",
                host=self.host,
            ) from e
        except (OSError, asyncssh.Error, asyncio.TimeoutError) as e:
            raise ProxmoxConnectionError(
                f"SSH connection failed: {e or type(e).__name__}",
                host=self.host,
                port=self.port,
            ) from e

        logger.info(f"SSH connection established to {self.host}")
        return conn

    async def _exec(self, cmd: list[str], *, read_only: bool = False) -> tuple[str, str, int]:
        """
        Run a command on the remote host.

        Args:
            cmd: Program and arguments, not quoted
            read_only: True if running the command twice is harmless

        Returns:
            (standard output, standard error, exit code)

        Raises:
            SSHError: If command execution fails
        """
        # The remote shell parses the command: every argument has to be quoted
        command = shell_join(cmd)

        async def run() -> asyncssh.SSHCompletedProcess:
            async with self._pool.connection(self._pool_key, self._create_connection) as conn:
                result = await asyncio.wait_for(
                    conn.run(command, check=False, encoding="utf-8", errors="replace"),
                    timeout=self.timeout,
                )
                if result.exit_status is None:
                    cause = f"signal {result.exit_signal[0]}" if result.exit_signal else "no status"
                    raise asyncssh.ConnectionLost(f"the command was interrupted ({cause})")
                return result

        def can_retry(error: Exception) -> bool:
            # In both cases, the command never started
            if isinstance(error, (ProxmoxConnectionError, asyncssh.ChannelOpenError)):
                return True
            return read_only and isinstance(error, (asyncssh.Error, ConnectionResetError))

        try:
            result = await retry_call(run, can_retry=can_retry, strategy=RETRY_STRATEGY)
        except asyncio.TimeoutError as e:
            raise SSHError(
                f"No answer after {self.timeout}s, the command may still be running",
                host=self.host,
            ) from e
        except (asyncssh.Error, OSError) as e:
            raise SSHError(f"Failed to execute SSH command: {e}", host=self.host) from e

        return str(result.stdout or ""), str(result.stderr or ""), result.exit_status or 0

    async def upload_file_obj(self, file_obj: IO[bytes], remote_path: str) -> None:
        """
        Copy a file object to the remote host with SFTP.

        Args:
            file_obj: File object opened in binary mode
            remote_path: Path of the file to create
        """
        attrs = asyncssh.SFTPAttrs(permissions=0o600)

        try:
            async with (
                self._pool.connection(self._pool_key, self._create_connection) as conn,
                conn.start_sftp_client() as sftp,
                sftp.open(remote_path, "wb", attrs) as remote_file,
            ):
                while chunk := await asyncio.to_thread(file_obj.read, UPLOAD_CHUNK_SIZE):
                    await remote_file.write(chunk)
        except (asyncssh.Error, OSError) as e:
            raise SSHError(f"Failed to copy the file: {e}", host=self.host) from e

    async def close(self) -> None:
        """Close session and pool."""
        if self._closed:
            return

        await super().close()

        # Close pool if we own it
        if self._own_pool:
            await self._pool.close()

        logger.info(f"SSH session closed for {self.host}")


class Backend(CommandBaseBackend):
    """
    Async SSH backend for Proxmox API.

    Provides SSH connectivity to remote Proxmox hosts with connection pooling.
    """

    name = "ssh"
    _session: SSHSession

    def __init__(
        self,
        host: str,
        *,
        port: int = 22,
        user: str = "root",
        service: str = "PVE",
        **options: Any,
    ) -> None:
        """
        Initialize SSH backend.

        Args:
            host: SSH host
            port: SSH port
            user: SSH username
            service: Service type (PVE, PMG)
            **options: Other options of SSHSession (password, private_key, passphrase,
                config_file, known_hosts, verify_host_key, forward_ssh_agent, sudo,
                timeout)
        """
        self.check_service(service)
        super().__init__(
            SSHSession(host, port=port, user=user, service=service, **options),
            target=f"{user}@{host}:{port}",
        )

    async def initialize(self) -> None:
        """Initialize backend."""
        await self._session.initialize()


__all__ = ["Backend", "SSHSession"]
