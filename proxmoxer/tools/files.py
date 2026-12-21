"""
Async file operations for Proxmoxer.

Provides high-level async API for uploading/downloading files to Proxmox storage
with checksum validation and retry logic.
"""

from __future__ import annotations

__author__ = "John Hollowell"
__copyright__ = "(c) John Hollowell 2023-2025"
__license__ = "MIT"

import asyncio
import hashlib
import logging
import re
from collections.abc import Callable
from enum import Enum
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urljoin, urlsplit

import aiofiles
import aiohttp

from ..exceptions import FileOperationError, ResourceException
from ..types import ResponseData
from .tasks import Tasks

CHECKSUM_CHUNK_SIZE = 1024 * 1024  # 1MB chunks for async reading
CHECKSUM_TIMEOUT = aiohttp.ClientTimeout(total=10)

logger = logging.getLogger(__name__)


class ChecksumInfo:
    """Checksum algorithm information."""

    def __init__(self, name: str, hex_size: int) -> None:
        """
        Initialize checksum info.

        Args:
            name: Algorithm name
            hex_size: Size of hex digest
        """
        self.name = name
        self.hex_size = hex_size

    def __str__(self) -> str:
        """Return algorithm name."""
        return self.name

    def __repr__(self) -> str:
        """Return detailed representation."""
        return f"{self.name} ({self.hex_size} digits)"


class SupportedChecksums(Enum):
    """
    Checksum types supported by Proxmox.

    Ordered by preference (strongest first).
    """

    SHA512 = ChecksumInfo("sha512", 128)
    SHA256 = ChecksumInfo("sha256", 64)
    SHA384 = ChecksumInfo("sha384", 96)
    SHA224 = ChecksumInfo("sha224", 56)
    MD5 = ChecksumInfo("md5", 32)
    SHA1 = ChecksumInfo("sha1", 40)


class Files:
    """
    Async file operations for Proxmox storage.

    Provides methods for uploading/downloading files with checksum validation.
    """

    def __init__(self, prox: Any, node: str, storage: str) -> None:
        """
        Initialize Files helper.

        Args:
            prox: ProxmoxAPI instance
            node: Node name
            storage: Storage name
        """
        self._prox = prox
        self._node = node
        self._storage = storage

    def __repr__(self) -> str:
        """Return string representation."""
        return f"Files ({self._node}/{self._storage} at {self._prox})"

    async def calculate_checksum(
        self,
        file_path: Path,
        algorithm: str = "sha256",
        *,
        progress_callback: Callable[[int, int], None] | None = None,
    ) -> str:
        """
        Calculate file checksum asynchronously.

        Args:
            file_path: Path to file
            algorithm: Hash algorithm name
            progress_callback: Optional callback (bytes_read, total_bytes)

        Returns:
            Hex digest string

        Raises:
            FileOperationError: If calculation fails
        """
        try:
            hasher = hashlib.new(algorithm)
            file_size = file_path.stat().st_size
            bytes_read = 0

            async with aiofiles.open(file_path, "rb") as f:
                while True:
                    chunk = await f.read(CHECKSUM_CHUNK_SIZE)
                    if not chunk:
                        break

                    hasher.update(chunk)
                    bytes_read += len(chunk)

                    if progress_callback:
                        progress_callback(bytes_read, file_size)

            logger.debug(f"Calculated {algorithm} checksum for {file_path}: {hasher.hexdigest()}")

            return hasher.hexdigest()

        except Exception as e:
            raise FileOperationError(
                f"Failed to calculate checksum: {e}",
                file_path=str(file_path),
                operation="checksum",
            ) from e

    async def upload_local_file_to_storage(
        self,
        filename: str | Path,
        *,
        content: str | None = None,
        do_checksum_check: bool = True,
        wait_for_task: bool = True,
        progress_callback: Callable[[int, int], None] | None = None,
    ) -> ResponseData:
        """
        Upload local file to Proxmox storage.

        Args:
            filename: Path to file
            content: Content type (iso, vztmpl or import), found from the name of
                the file by default
            do_checksum_check: Calculate and verify checksum
            wait_for_task: Wait for upload task to complete
            progress_callback: Optional progress callback of the checksum calculation

        Returns:
            Task status

        Raises:
            FileOperationError: If upload fails
        """
        file_path = Path(filename)

        if not file_path.is_file():
            raise FileOperationError(
                f"File does not exist: {file_path}",
                file_path=str(file_path),
                operation="upload",
            )

        upload_params: dict[str, Any] = {"content": content or get_content_type(file_path.name)}

        try:
            if do_checksum_check:
                checksum_type = next(
                    (
                        info.value.name
                        for info in SupportedChecksums
                        if info.value.name in hashlib.algorithms_available
                    ),
                    None,
                )

                if checksum_type is None:
                    logger.warning("No supported checksum algorithm found, skipping validation")
                else:
                    upload_params["checksum-algorithm"] = checksum_type
                    upload_params["checksum"] = await self.calculate_checksum(
                        file_path,
                        checksum_type,
                        progress_callback=progress_callback,
                    )

            logger.info(f"Uploading {file_path.name} to {self._node}/{self._storage}")

            # The file is read while it is sent, it does not have to fit in memory
            with file_path.open("rb") as file_obj:
                upid = (
                    await self._prox.nodes(self._node)
                    .storage(self._storage)
                    .upload.post(
                        **upload_params,
                        filename=(file_path.name, file_obj),
                    )
                )

            return await self._get_result(upid, wait_for_task)

        except Exception as e:
            raise FileOperationError(
                f"Failed to upload file: {e}",
                file_path=str(file_path),
                operation="upload",
            ) from e

    async def download_file_to_storage(
        self,
        url: str,
        *,
        content: str | None = None,
        filename: str | None = None,
        checksum: str | None = None,
        checksum_type: str | None = None,
        wait_for_task: bool = True,
    ) -> ResponseData:
        """
        Download file from URL to Proxmox storage.

        Args:
            url: File URL
            content: Content type (iso, vztmpl or import), found from the name of
                the file by default
            filename: Name of the file in the storage, given by the server by default
            checksum: Optional checksum value
            checksum_type: Optional checksum algorithm
            wait_for_task: Wait for download task completion

        Returns:
            Task status

        Raises:
            FileOperationError: If download fails
        """
        if (checksum is None) != (checksum_type is None):
            raise FileOperationError(
                "Must provide both checksum and checksum_type, or neither",
                file_path=url,
                operation="download",
            )

        try:
            url_name = get_url_filename(url)

            if filename is None:
                file_info = await self.get_file_info(url) or {}
                filename = file_info.get("filename") or url_name

            # Auto-discover checksum if not provided
            if checksum is None:
                checksum, checksum_info = await self.get_checksums_from_file_url(url, url_name)
                checksum_type = checksum_info.name if checksum_info else None

            download_params: dict[str, Any] = {
                "content": content or get_content_type(filename),
                "filename": filename,
                "url": url,
            }

            if checksum and checksum_type:
                download_params["checksum-algorithm"] = checksum_type
                download_params["checksum"] = checksum

            logger.info(f"Downloading {url} to {self._node}/{self._storage}")

            storage = self._prox.nodes(self._node).storage(self._storage)
            upid = await storage("download-url").post(**download_params)

            return await self._get_result(upid, wait_for_task)

        except Exception as e:
            raise FileOperationError(
                f"Failed to download file: {e}",
                file_path=url,
                operation="download",
            ) from e

    async def _get_result(self, upid: str, wait_for_task: bool) -> ResponseData:
        """Get the status of a task, once it is over if wait_for_task is set."""
        if wait_for_task:
            return await Tasks.wait_for_task(self._prox, upid)
        return await Tasks.get_task_status(self._prox, upid)

    async def get_file_info(self, url: str) -> dict[str, Any] | None:
        """
        Get file information from URL, as seen by the Proxmox node.

        Args:
            url: File URL

        Returns:
            Dictionary with filename, content_type and content_length (None when
            unknown), or None if the node cannot get them
        """
        try:
            info = await self._prox.nodes(self._node)("query-url-metadata").get(url=url)
        except ResourceException as e:
            logger.warning(f"Failed to get file info for {url}: {e}")
            return None

        return {
            "filename": info.get("filename"),
            "content_type": info.get("mimetype"),
            "content_length": info.get("size"),
        }

    async def get_checksums_from_file_url(
        self, url: str, filename: str | None = None
    ) -> tuple[str | None, ChecksumInfo | None]:
        """
        Try to discover checksums from common checksum file URLs.

        For https://host/dir/file.iso, looks for https://host/dir/SHA512SUMS, then
        https://host/dir/file.iso.sha512 and .SHA512, with each algorithm.

        Args:
            url: Base file URL
            filename: Name of the file in the checksum files (default: name in the URL)

        Returns:
            Tuple of (checksum, checksum_info) or (None, None)
        """
        filename = filename or get_url_filename(url)

        async with aiohttp.ClientSession(timeout=CHECKSUM_TIMEOUT) as session:
            for info in (c.value for c in SupportedChecksums):
                for checksum_url in (
                    urljoin(url, f"{info.name.upper()}SUMS"),
                    f"{url}.{info.name}",
                    f"{url}.{info.name.upper()}",
                ):
                    try:
                        async with session.get(checksum_url) as resp:
                            if resp.status != 200:
                                continue
                            content = await resp.text(errors="replace")
                    except (aiohttp.ClientConnectionError, asyncio.TimeoutError) as e:
                        # The other files are on the same server
                        logger.warning(f"Could not look for the checksum of {url}: {e!r}")
                        return None, None
                    except aiohttp.ClientError as e:
                        logger.debug(f"Cannot read {checksum_url}: {e}")
                        continue

                    checksum = find_checksum(content, filename, info)
                    if checksum:
                        logger.debug(f"Found {info.name} checksum in {checksum_url}")
                        return checksum, info

        logger.warning(f"Could not find checksum for {url}")
        return None, None


def get_url_filename(url: str) -> str:
    """
    Get the name of the file that a URL points to.

    Args:
        url: File URL

    Returns:
        Last part of the path
    """
    return unquote(urlsplit(url).path).rsplit("/", 1)[-1]


def get_content_type(filename: str) -> str:
    """
    Get the Proxmox content type that matches the name of a file.

    Args:
        filename: Name of the file

    Returns:
        "iso", "import" (disk image or virtual appliance) or "vztmpl"
    """
    name = filename.lower()
    if name.endswith((".iso", ".img")):
        return "iso"
    if name.endswith((".ova", ".ovf", ".qcow2", ".raw", ".vmdk")):
        return "import"
    return "vztmpl"


def find_checksum(content: str, filename: str, info: ChecksumInfo) -> str | None:
    """
    Find the checksum of a file in the content of a checksum file.

    Args:
        content: Content of the checksum file. Both "<checksum>  <filename>" and
            "SHA256 (<filename>) = <checksum>" are supported, as well as a checksum alone
        filename: Name of the file
        info: Algorithm of the checksum

    Returns:
        Checksum or None
    """
    checksum = rf"\b[0-9a-fA-F]{{{info.hex_size}}}\b"
    # The name must be whole: "a.iso" is not "extra.iso" nor "a.iso.zsync"
    name = rf"(?:^|[\s*/(]){re.escape(filename)}(?:[\s)]|$)"

    for line in content.splitlines():
        found = re.search(checksum, line)
        if found and (re.search(name, line) or line.strip() == found.group()):
            return found.group().lower()

    return None


__all__ = [
    "Files",
    "ChecksumInfo",
    "SupportedChecksums",
]
