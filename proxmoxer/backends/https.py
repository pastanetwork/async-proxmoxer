"""
Async HTTPS backend for Proxmoxer using aiohttp.

Provides async HTTP communication with Proxmox services including
authentication, file uploads, and connection pooling.
"""

from __future__ import annotations

__author__ = "Oleg Butovich"
__copyright__ = "(c) Oleg Butovich 2013-2024"
__license__ = "MIT"

import asyncio
import logging
import os
import platform
import ssl
import time
import uuid
from collections.abc import AsyncIterator
from shlex import split as shell_split
from typing import IO, Any
from urllib.parse import urlencode

import aiohttp

from ..core import SERVICES, as_file
from ..exceptions import AuthenticationError, ConfigurationError
from ..exceptions import ConnectionError as ProxmoxConnectionError
from ..retry import RetryStrategy, retry_call
from ..serializers import JsonSerializer, get_serializer

logger = logging.getLogger(__name__)

RETRY_STRATEGY = RetryStrategy(max_attempts=3, initial_delay=0.5)


def build_ssl(
    verify_ssl: bool | str | ssl.SSLContext = True,
    cert: str | tuple[str, str] | None = None,
) -> bool | ssl.SSLContext:
    """
    Build the value of the "ssl" argument of aiohttp.

    Args:
        verify_ssl: True to use the system CAs, False to accept any certificate,
            a path to a CA file or directory, or a ready-made SSLContext
        cert: Client certificate: a PEM file holding the certificate and its key,
            or a (certificate, key) tuple

    Returns:
        True or False when aiohttp's own default is enough, an SSLContext otherwise
    """
    if isinstance(verify_ssl, ssl.SSLContext):
        if cert is not None:
            raise ConfigurationError(
                "Load the client certificate into the SSLContext instead of using cert",
                option="cert",
            )
        return verify_ssl

    if cert is None and isinstance(verify_ssl, bool):
        return verify_ssl

    context = ssl.create_default_context()
    if isinstance(verify_ssl, (str, os.PathLike)):
        is_dir = os.path.isdir(verify_ssl)
        context = ssl.create_default_context(
            cafile=None if is_dir else verify_ssl,
            capath=verify_ssl if is_dir else None,
        )
    elif not verify_ssl:
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE

    if cert is not None:
        if isinstance(cert, (str, os.PathLike)):
            context.load_cert_chain(cert)
        else:
            context.load_cert_chain(*cert)

    return context


def get_proxy(proxies: str | dict[str, str] | None) -> str | None:
    """
    Get the proxy URL to use for HTTPS requests.

    Args:
        proxies: Proxy URL, or a dictionary by scheme such as {"https": "http://proxy:3128"}

    Returns:
        Proxy URL or None
    """
    if isinstance(proxies, dict):
        return proxies.get("https") or proxies.get("all")
    return proxies


class ProxmoxHTTPAuthBase:
    """Base class for authentication handlers."""

    def __init__(
        self,
        *,
        timeout: float = 5.0,
        service: str = "PVE",
        verify_ssl: bool | str | ssl.SSLContext = True,
        cert: str | tuple[str, str] | None = None,
        proxies: str | dict[str, str] | None = None,
    ) -> None:
        """
        Initialize auth base.

        Args:
            timeout: Request timeout in seconds
            service: Service type (PVE, PMG, PBS, PDM)
            verify_ssl: Certificate verification (see build_ssl)
            cert: Client certificate for mutual TLS (see build_ssl)
            proxies: Proxy URL or dictionary (see get_proxy)
        """
        self.timeout = aiohttp.ClientTimeout(total=timeout)
        self.service = service
        self.verify_ssl = verify_ssl
        self.cert = cert
        self.ssl = build_ssl(verify_ssl, cert)
        self.proxy = get_proxy(proxies)

    async def initialize(self) -> None:
        """Get ready to authenticate requests."""

    async def get_cookies(self) -> dict[str, str]:
        """Get cookies for authentication."""
        return {}

    async def get_tokens(self) -> tuple[str | None, str | None]:
        """Get auth and CSRF tokens."""
        return None, None

    async def get_headers(self, method: str) -> dict[str, str]:
        """
        Get the headers that authenticate a request.

        Args:
            method: HTTP method

        Returns:
            Headers to add to the request
        """
        return {}


class ProxmoxHTTPAuth(ProxmoxHTTPAuthBase):
    """
    Password-based authentication with automatic ticket renewal.

    Proxmox uses ticket-based authentication with a 2-hour expiration.
    This handler automatically renews tickets before they expire, and logs in
    again with the password when the ticket has already expired.
    """

    renew_age = 3600  # Renew after 1 hour (before 2-hour expiration)

    def __init__(
        self,
        username: str,
        password: str,
        *,
        otp: str | None = None,
        otptype: str = "totp",
        base_url: str = "",
        **kwargs: Any,
    ) -> None:
        """
        Initialize password authentication.

        Args:
            username: Username (e.g., "root@pam")
            password: Password
            otp: One-Time Password for 2FA
            otptype: Type of the One-Time Password ("totp", "yubico", "recovery")
            base_url: Base URL for API
            **kwargs: Additional auth options
        """
        super().__init__(**kwargs)
        self.base_url = base_url
        self.username = username
        self.password = password
        self.otp = otp
        self.otptype = otptype

        self.pve_auth_ticket: str = ""
        self.csrf_prevention_token: str = ""
        self.birth_time: float = 0.0
        self._lock = asyncio.Lock()

    def _error(self, message: str, **context: Any) -> AuthenticationError:
        return AuthenticationError(
            f"Couldn't authenticate user: {message}",
            auth_method="password",
            username=self.username,
            **context,
        )

    async def _request_ticket(self, **data: str) -> tuple[str, dict[str, Any]]:
        """Send credentials and return the ticket with the rest of the answer."""
        async with (
            aiohttp.ClientSession(
                timeout=self.timeout, cookie_jar=aiohttp.DummyCookieJar()
            ) as session,
            session.post(
                f"{self.base_url}/access/ticket",
                data={"username": self.username, **data},
                ssl=self.ssl,
                proxy=self.proxy,
                allow_redirects=False,
            ) as resp,
        ):
            if resp.status != 200:
                raise self._error(resp.reason or "login refused", status_code=resp.status)

            answer = (await resp.json(content_type=None) or {}).get("data")
            if not answer:
                raise self._error("empty answer from the server")

            # PDM returns the ticket in a cookie, not in the body
            ticket = answer.get("ticket") or next((c.value for c in resp.cookies.values()), None)
            if not ticket:
                raise self._error("no ticket in the answer from the server")

            return ticket, answer

    async def _get_new_tokens(self, password: str | None = None, otp: str | None = None) -> None:
        """
        Acquire new authentication tokens from Proxmox.

        Args:
            password: Password (None to renew from the current ticket)
            otp: One-Time Password
        """
        ticket, answer = await self._request_ticket(
            password=self.pve_auth_ticket if password is None else password
        )

        if answer.get("NeedTFA") or "!tfa!" in ticket:
            if otp is None:
                raise self._error("missing Two Factor Authentication (TFA)")
            ticket, answer = await self._request_ticket(
                **{"tfa-challenge": ticket, "password": f"{self.otptype}:{otp}"}
            )

        self.birth_time = time.monotonic()
        self.pve_auth_ticket = ticket
        self.csrf_prevention_token = answer["CSRFPreventionToken"]

        logger.debug(f"Acquired new auth ticket for {self.username}")

    async def _renew(self) -> None:
        """Renew the ticket, with the password if the current one is no longer accepted."""
        try:
            await self._get_new_tokens()
        except AuthenticationError:
            if self.otp is not None:
                raise  # a One-Time Password cannot be sent twice
            await self._get_new_tokens(password=self.password)

    async def initialize(self) -> None:
        """Initialize authentication by acquiring initial token."""
        await self._get_new_tokens(password=self.password, otp=self.otp)

    async def get_cookies(self) -> dict[str, str]:
        """Get authentication cookies."""
        return {f"{self.service}AuthCookie": self.pve_auth_ticket}

    async def get_tokens(self) -> tuple[str, str]:
        """Get auth and CSRF tokens."""
        return self.pve_auth_ticket, self.csrf_prevention_token

    async def get_headers(self, method: str) -> dict[str, str]:
        """
        Get the ticket cookie and the CSRF token, renewing the ticket if needed.

        Args:
            method: HTTP method

        Returns:
            Headers to add to the request
        """
        async with self._lock:
            age = time.monotonic() - self.birth_time

            if age >= self.renew_age:
                logger.debug(f"Refreshing ticket (age {age:.1f}s)")
                await self._renew()

            # Written by hand: a cookie jar would put quotes around the ticket,
            # which Proxmox takes as a part of it
            cookies = await self.get_cookies()
            headers = {"Cookie": "; ".join(f"{k}={v}" for k, v in cookies.items())}

            # Only send the CSRF token when it is needed (reduce interception risk)
            if method != "GET":
                headers["CSRFPreventionToken"] = self.csrf_prevention_token

            return headers


class ProxmoxHTTPApiTokenAuth(ProxmoxHTTPAuthBase):
    """
    API Token authentication.

    More secure and recommended for automation. No session management needed.
    """

    def __init__(
        self,
        username: str,
        token_name: str,
        token_value: str,
        **kwargs: Any,
    ) -> None:
        """
        Initialize API token authentication.

        Args:
            username: Username (e.g., "root@pam")
            token_name: Token name
            token_value: Token secret value
            **kwargs: Additional auth options
        """
        super().__init__(**kwargs)
        self.username = username
        self.token_name = token_name
        self.token_value = token_value

    async def get_headers(self, method: str) -> dict[str, str]:
        """
        Get the header that holds the API token.

        Args:
            method: HTTP method

        Returns:
            Headers to add to the request
        """
        token_separator = SERVICES[self.service]["token_separator"]
        return {
            "Authorization": (
                f"{self.service}APIToken={self.username}!{self.token_name}"
                f"{token_separator}{self.token_value}"
            )
        }


class AsyncResponse:
    """
    Wrapper for aiohttp response to match expected interface.

    Provides compatibility with serializers expecting status_code,
    content, text, and reason attributes.
    """

    def __init__(
        self,
        status_code: int,
        content: bytes,
        text: str,
        reason: str | None = None,
    ) -> None:
        """
        Initialize response wrapper.

        Args:
            status_code: HTTP status code
            content: Response body as bytes
            text: Response body as text
            reason: HTTP reason phrase
        """
        self.status_code = status_code
        self.content = content
        self.text = text
        self.reason = reason


class ProxmoxHttpSession:
    """
    Async HTTP session for Proxmox API with file upload support.

    Handles:
    - Authentication
    - File uploads with streaming
    - Command splitting for QEMU exec
    - Connection pooling
    - Retries, only when replaying the request is safe
    """

    def __init__(
        self,
        auth: ProxmoxHTTPAuthBase,
        *,
        verify_ssl: bool | str | ssl.SSLContext = True,
        timeout: float | None = 5.0,
        connector: aiohttp.BaseConnector | None = None,
        cert: str | tuple[str, str] | None = None,
        proxies: str | dict[str, str] | None = None,
    ) -> None:
        """
        Initialize async HTTP session.

        Args:
            auth: Authentication handler
            verify_ssl: Certificate verification (see build_ssl)
            timeout: Default timeout in seconds (uploads only use it to connect)
            connector: Optional custom aiohttp connector
            cert: Client certificate for mutual TLS (see build_ssl)
            proxies: Proxy URL or dictionary (see get_proxy)
        """
        self.auth = auth
        self.verify_ssl = verify_ssl
        self.default_timeout = aiohttp.ClientTimeout(total=timeout)

        self._ssl = build_ssl(verify_ssl, cert)
        self._proxy = get_proxy(proxies)
        self._connector = connector
        self._sessions: dict[str, aiohttp.ClientSession] = {}
        self._closed = False

    def _get_session(self, method: str) -> aiohttp.ClientSession:
        """
        Get or create the aiohttp session for a method.

        Reads share kept-alive connections. Each write opens its own connection: a
        kept-alive one can be closed by the server at the very moment the request is
        sent, and nothing then tells whether the write was applied.
        """
        kind = "read" if method == "GET" else "write"
        session = self._sessions.get(kind)

        if session is None or session.closed:
            session = aiohttp.ClientSession(
                connector=self._connector
                or aiohttp.TCPConnector(ssl=self._ssl, limit=100, force_close=kind == "write"),
                connector_owner=self._connector is None,
                cookie_jar=aiohttp.DummyCookieJar(),
                timeout=self.default_timeout,
                headers={"Accept": ", ".join(JsonSerializer().content_types)},
            )
            if kind == "write":
                # aiohttp sends PUT and DELETE again by itself when the connection drops.
                # Deleting "the rule at position 3" twice deletes two rules.
                session._retry_connection = False
            self._sessions[kind] = session

        return session

    async def request(
        self,
        method: str,
        url: str,
        *,
        params: dict[str, Any] | None = None,
        data: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> AsyncResponse:
        """
        Make async HTTP request.

        A GET is retried after a connection error or a timeout. Any other method is
        only retried when the connection could not be opened: past that point, the
        server may have applied the change.

        Args:
            method: HTTP method
            url: Request URL
            params: Query parameters
            data: Request body data. A file object, or a (filename, file object)
                tuple, is uploaded
            **kwargs: Additional aiohttp options

        Returns:
            AsyncResponse object
        """
        if self._closed:
            raise ProxmoxConnectionError("Session is closed")

        method = method.upper()
        data = dict(data or {})

        # Split QEMU exec commands for proper parsing (issue #89)
        command = data.get("command")
        if (
            url.endswith("agent/exec")
            and isinstance(command, str)
            and "Windows" not in platform.platform()
        ):
            data["command"] = shell_split(command)

        return await retry_call(
            lambda: self._send(method, url, params, data, **kwargs),
            can_retry=lambda error: _can_retry(method, error),
            strategy=RETRY_STRATEGY,
        )

    async def _send(
        self,
        method: str,
        url: str,
        params: dict[str, Any] | None,
        data: dict[str, Any],
        *,
        headers: dict[str, str] | None = None,
        **kwargs: Any,
    ) -> AsyncResponse:
        """Send a request once."""
        body, body_headers = _encode_body(data)
        headers = {**body_headers, **(headers or {}), **await self.auth.get_headers(method)}

        if isinstance(body, MultipartBody):
            # The time to send a file depends on its size, not on the server
            kwargs.setdefault(
                "timeout",
                aiohttp.ClientTimeout(total=None, sock_connect=self.default_timeout.total),
            )

        async with self._get_session(method).request(
            method,
            url,
            params=params,
            data=body.stream() if isinstance(body, MultipartBody) else body,
            headers=headers,
            proxy=self._proxy,
            # Following a redirect would turn a POST into a GET
            allow_redirects=method == "GET",
            **kwargs,
        ) as resp:
            content = await resp.read()

            return AsyncResponse(
                status_code=resp.status,
                content=content,
                text=content.decode("utf-8", errors="replace"),
                reason=resp.reason,
            )

    async def close(self) -> None:
        """Close session and cleanup."""
        if self._closed:
            return

        self._closed = True

        for session in self._sessions.values():
            await session.close()

        if self._connector and not self._connector.closed:
            await self._connector.close()


class Backend:
    """
    Async HTTPS backend for Proxmox API.

    Provides async HTTP communication with automatic authentication,
    connection pooling, and file upload support.
    """

    def __init__(
        self,
        host: str,
        *,
        user: str | None = None,
        password: str | None = None,
        otp: str | None = None,
        otptype: str = "totp",
        port: int | None = None,
        verify_ssl: bool | str | ssl.SSLContext = True,
        mode: str = "json",
        timeout: float = 5.0,
        token_name: str | None = None,
        token_value: str | None = None,
        full_token_id: str | None = None,
        path_prefix: str | None = None,
        service: str = "PVE",
        cert: str | tuple[str, str] | None = None,
        proxies: str | dict[str, str] | None = None,
    ) -> None:
        """
        Initialize HTTPS backend.

        Args:
            host: Proxmox server hostname/IP
            user: Username (e.g., "root@pam")
            password: Password
            otp: One-Time Password for 2FA
            otptype: Type of the One-Time Password ("totp", "yubico", "recovery")
            port: Port (default: service-specific)
            verify_ssl: True, False, a path to a CA file or directory, or an SSLContext
            mode: Response mode (json)
            timeout: Request timeout in seconds (file uploads only use it to connect)
            token_name: API token name (requires user parameter)
            token_value: API token value (UUID)
            full_token_id: Full API token ID in format "user@realm!tokenname"
                          (convenient alternative to separate user+token_name)
            path_prefix: URL path prefix for reverse proxy
            service: Service type (PVE, PMG, PBS, PDM)
            cert: Client certificate for mutual TLS: path to a PEM file, or a
                (certificate, key) tuple
            proxies: Proxy URL, or a dictionary such as {"https": "http://proxy:3128"}

        Examples:
            # Method 1: Separate user and token_name
            Backend(host="pve.local", user="root@pam", token_name="mytoken", token_value="uuid")

            # Method 2: Full token ID (more convenient)
            Backend(host="pve.local", full_token_id="root@pam!mytoken", token_value="uuid")
        """
        self.cert = cert
        self.proxies = proxies
        self.mode = mode

        # Parse host and port
        host_port = ""
        if len(host.split(":")) > 2:  # IPv6
            if host.startswith("["):
                if "]:" in host:
                    host, host_port = host.rsplit(":", 1)
            else:
                host = f"[{host}]"
        elif ":" in host:
            host, host_port = host.split(":")

        port = int(host_port) if host_port.isdigit() else port

        # Use default port if not specified
        if not port:
            port = SERVICES[service]["default_port"]

        # Build base URL
        if path_prefix is not None:
            self.base_url = f"https://{host}:{port}/{path_prefix}/api2/{mode}"
        else:
            self.base_url = f"https://{host}:{port}/api2/{mode}"

        # Parse full_token_id if provided (format: user@realm!tokenname)
        if full_token_id is not None and "!" in full_token_id:
            user, token_name = full_token_id.split("!", 1)

        # Setup authentication
        auth_options: dict[str, Any] = {
            "verify_ssl": verify_ssl,
            "timeout": timeout,
            "service": service,
            "cert": cert,
            "proxies": proxies,
        }
        self.auth: ProxmoxHTTPAuthBase

        if token_name is not None:
            if "token" not in SERVICES[service]["supported_https_auths"]:
                raise ConfigurationError(
                    f"{service} does not support API Token authentication",
                    option="token_name",
                    value=token_name,
                )

            self.auth = ProxmoxHTTPApiTokenAuth(
                user or "", token_name, token_value or "", **auth_options
            )
        elif password is not None:
            if "password" not in SERVICES[service]["supported_https_auths"]:
                raise ConfigurationError(
                    f"{service} does not support password authentication",
                    option="password",
                )

            self.auth = ProxmoxHTTPAuth(
                user or "",
                password,
                otp=otp,
                otptype=otptype,
                base_url=self.base_url,
                **auth_options,
            )
        else:
            raise ConfigurationError(
                "No valid authentication credentials were supplied",
                option="auth",
            )

        self._session: ProxmoxHttpSession | None = None
        self._serializer = get_serializer("https")

    async def initialize(self) -> None:
        """Initialize backend and authentication."""
        await self.auth.initialize()

    def get_session(self) -> ProxmoxHttpSession:
        """Get or create HTTP session."""
        if self._session is None:
            self._session = ProxmoxHttpSession(
                self.auth,
                verify_ssl=self.auth.verify_ssl,
                timeout=self.auth.timeout.total,
                cert=self.cert,
                proxies=self.proxies,
            )
        return self._session

    def get_base_url(self) -> str:
        """Get base URL for API requests."""
        return self.base_url

    def get_serializer(self) -> JsonSerializer:
        """Get JSON serializer."""
        return self._serializer

    async def get_tokens(self) -> tuple[str | None, str | None]:
        """Get auth and CSRF tokens."""
        return await self.auth.get_tokens()

    async def close(self) -> None:
        """Close backend and cleanup resources."""
        if self._session:
            await self._session.close()


def _can_retry(method: str, error: Exception) -> bool:
    """Tell whether a failed request can be sent again without any side effect."""
    if isinstance(error, aiohttp.ClientSSLError):
        return False  # a refused certificate stays refused
    if isinstance(error, (aiohttp.ClientConnectorError, aiohttp.ConnectionTimeoutError)):
        return True  # the request never left
    return method == "GET" and isinstance(
        error,
        (aiohttp.ClientConnectionError, aiohttp.ClientPayloadError, asyncio.TimeoutError),
    )


def split_file(value: Any) -> tuple[str, IO[bytes]] | None:
    """
    Get the name and the file object of a value to upload.

    Args:
        value: Parameter value

    Returns:
        (filename, file object), or None if the value is not a file
    """
    if isinstance(value, (list, tuple)):
        if len(value) == 2 and (file_obj := as_file(value[1])) is not None:
            return str(value[0]), file_obj
        return None

    file_obj = as_file(value)
    if file_obj is None:
        return None

    name = getattr(value, "name", None)
    # The name of a temporary file can be a number (its descriptor)
    return (os.path.basename(name) if isinstance(name, str) else "") or "upload", file_obj


# Fields of an upload, in the order that the API server of Proxmox reads them
UPLOAD_FIELDS = ("content", "checksum-algorithm", "checksum")


def _quote(value: str) -> str:
    """Escape a name for a Content-Disposition header, as browsers do."""
    return value.replace('"', "%22").replace("\r", "%0D").replace("\n", "%0A")


class MultipartBody:
    """
    Body of an upload, written the way the API server of Proxmox reads it.

    It parses the body itself, and is stricter than the standard: the fields come in the
    order of UPLOAD_FIELDS, the file comes last, Content-Disposition is the first header
    of its part, and the length is known in advance (no chunked encoding). The file is
    read while it is sent, it does not have to fit in memory.
    """

    chunk_size = 1024 * 1024

    def __init__(
        self, fields: list[tuple[str, str]], files: list[tuple[str, str, IO[bytes]]]
    ) -> None:
        """
        Prepare the body.

        Args:
            fields: Names and values of the fields
            files: Names of the fields, names of the files and file objects, which are
                sent from their current position
        """
        self.boundary = uuid.uuid4().hex
        self._pieces: list[bytes | tuple[IO[bytes], int]] = []
        for name, value in fields:
            self._add_part(f'name="{_quote(name)}"', value.encode())
        for name, filename, file_obj in files:
            self._add_part(
                f'name="{_quote(name)}"; filename="{_quote(filename)}"\r\n'
                "Content-Type: application/octet-stream"
            )
            self._pieces.append((file_obj, get_file_size(file_obj) - file_obj.tell()))
            self._pieces.append(b"\r\n")
        self._pieces.append(f"--{self.boundary}--\r\n".encode())

    def _add_part(self, disposition: str, value: bytes | None = None) -> None:
        head = f"--{self.boundary}\r\nContent-Disposition: form-data; {disposition}\r\n\r\n"
        self._pieces.append(head.encode() + (b"" if value is None else value + b"\r\n"))

    @property
    def size(self) -> int:
        """Length of the body in bytes."""
        return sum(len(p) if isinstance(p, bytes) else p[1] for p in self._pieces)

    @property
    def headers(self) -> dict[str, str]:
        """Headers that describe the body."""
        return {
            "Content-Type": f"multipart/form-data; boundary={self.boundary}",
            "Content-Length": str(self.size),
        }

    async def stream(self) -> AsyncIterator[bytes]:
        """Produce the body, reading the files without blocking the event loop."""
        for piece in self._pieces:
            if isinstance(piece, bytes):
                yield piece
                continue
            file_obj, left = piece
            while left:
                chunk = await asyncio.to_thread(file_obj.read, min(left, self.chunk_size))
                if not chunk:
                    raise OSError("The file got shorter while it was uploaded")
                left -= len(chunk)
                yield chunk


def _encode_body(data: dict[str, Any]) -> tuple[str | MultipartBody | None, dict[str, str]]:
    """Encode the body of a request, and return it with its headers."""
    files = {k: file for k, v in data.items() if (file := split_file(v))}

    if not files:
        if not data:
            return None, {}
        return (
            urlencode(data, doseq=True),
            {"Content-Type": "application/x-www-form-urlencoded"},
        )

    names = sorted(
        (k for k in data if k not in files),
        key=lambda k: UPLOAD_FIELDS.index(k) if k in UPLOAD_FIELDS else len(UPLOAD_FIELDS),
    )
    fields = [
        (k, str(item))
        for k in names
        for item in (data[k] if isinstance(data[k], (list, tuple)) else [data[k]])
    ]
    body = MultipartBody(fields, [(k, name, f) for k, (name, f) in files.items()])
    return body, body.headers


def get_file_size(file_obj: IO[bytes]) -> int:
    """
    Get total size of file object without changing cursor position.

    Args:
        file_obj: File object

    Returns:
        File size in bytes
    """
    starting_cursor = file_obj.tell()
    file_obj.seek(0, os.SEEK_END)
    size = file_obj.tell()
    file_obj.seek(starting_cursor)
    return size


__all__ = [
    "Backend",
    "ProxmoxHTTPApiTokenAuth",
    "ProxmoxHTTPAuth",
    "ProxmoxHttpSession",
]
