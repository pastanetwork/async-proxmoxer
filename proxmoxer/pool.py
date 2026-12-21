"""
Connection pooling for Proxmoxer.

Manages reusable connections with health checking, limits, and automatic cleanup.
"""

from __future__ import annotations

import asyncio
import contextlib
import inspect
import logging
import time
from collections import Counter, defaultdict
from collections.abc import AsyncIterator, Awaitable, Callable
from typing import Any, Generic, TypeVar

from .exceptions import ConnectionError as ProxmoxConnectionError
from .exceptions import ProxmoxError
from .types import PoolConfig

logger = logging.getLogger(__name__)

T = TypeVar("T")


class PooledConnection(Generic[T]):
    """
    Wrapper for a pooled connection with metadata.

    Tracks creation time, last use, and health status.
    """

    def __init__(self, connection: T, key: str) -> None:
        """
        Initialize pooled connection.

        Args:
            connection: The actual connection object
            key: Unique key identifying this connection
        """
        self.connection = connection
        self.key = key
        self.created_at = time.time()
        self.last_used_at = time.time()
        self.use_count = 0
        self.is_healthy = True

    def mark_used(self) -> None:
        """Mark connection as recently used."""
        self.last_used_at = time.time()
        self.use_count += 1

    def mark_unhealthy(self) -> None:
        """Mark connection as unhealthy."""
        self.is_healthy = False

    @property
    def age(self) -> float:
        """Get connection age in seconds."""
        return time.time() - self.created_at

    @property
    def idle_time(self) -> float:
        """Get time since last use in seconds."""
        return time.time() - self.last_used_at


class ConnectionPool(Generic[T]):
    """
    Generic connection pool with health checking and auto-cleanup.

    Features:
    - Maximum number of connections in use at the same time (with semaphore)
    - Connection reuse with keep-alive
    - Automatic cleanup of stale connections
    - Health checking
    - Per-key (host/user) pooling

    Example:
        async with pool.connection("host:22:root", connect) as conn:
            await conn.run("true")
    """

    def __init__(
        self,
        *,
        max_connections: int = 100,
        max_keepalive: int = 10,
        keepalive_timeout: float = 300.0,
        ttl_dns_cache: int = 300,
        cleanup_interval: float = 60.0,
        is_alive: Callable[[T], bool] | None = None,
    ) -> None:
        """
        Initialize connection pool.

        Args:
            max_connections: Maximum connections in use at the same time
            max_keepalive: Maximum connections to keep alive per key
            keepalive_timeout: Timeout for idle connections (seconds)
            ttl_dns_cache: DNS cache TTL (seconds)
            cleanup_interval: Interval for cleanup task (seconds)
            is_alive: Tells whether an idle connection can still be used
        """
        self.max_connections = max_connections
        self.max_keepalive = max_keepalive
        self.keepalive_timeout = keepalive_timeout
        self.ttl_dns_cache = ttl_dns_cache
        self.cleanup_interval = cleanup_interval
        self._is_alive = is_alive

        # Idle connections: key -> list of PooledConnection
        self._connections: dict[str, list[PooledConnection[T]]] = defaultdict(list)
        # Connections handed out by acquire(): id(connection) -> PooledConnection
        self._in_use: dict[int, PooledConnection[T]] = {}
        # Calls to acquire() that have no connection yet: key -> number of calls
        self._waiting: Counter[str] = Counter()
        self._lock = asyncio.Lock()
        self._semaphore = asyncio.Semaphore(max_connections)

        # Stats
        self._stats = {
            "total_created": 0,
            "total_reused": 0,
            "total_closed": 0,
            "total_evicted": 0,
        }

        # Cleanup task
        self._cleanup_task: asyncio.Task[None] | None = None
        self._closed = False

    async def start(self) -> None:
        """Start the connection pool and cleanup task."""
        if self._cleanup_task is None:
            self._cleanup_task = asyncio.create_task(self._cleanup_loop())
            logger.info("Connection pool started")

    async def close(self) -> None:
        """Close all connections and stop cleanup task."""
        if self._closed:
            return

        self._closed = True

        # Stop cleanup task
        if self._cleanup_task:
            self._cleanup_task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await self._cleanup_task

        # Close all connections
        async with self._lock:
            for conns in self._connections.values():
                for pooled_conn in conns:
                    await self._close_connection(pooled_conn.connection)
                    self._stats["total_closed"] += 1
            self._connections.clear()

        logger.info(f"Connection pool closed. Stats: {self._stats}")

    async def __aenter__(self) -> ConnectionPool[T]:
        """Start the pool."""
        await self.start()
        return self

    async def __aexit__(self, *exc_info: object) -> None:
        """Close the pool."""
        await self.close()

    async def acquire(
        self,
        key: str,
        factory: Callable[[], Awaitable[T]],
    ) -> T:
        """
        Acquire a connection from the pool or create a new one.

        Every acquired connection must be given back with release(), including the
        ones reported to mark_unhealthy(). connection() does it by itself.

        Args:
            key: Unique key for connection grouping (e.g., "host:port:user")
            factory: Async factory function to create new connections

        Returns:
            Connection object

        Raises:
            ProxmoxConnectionError: If pool is closed or factory fails
        """
        if self._closed:
            raise ProxmoxConnectionError("Connection pool is closed")

        self._waiting[key] += 1
        try:
            await self._semaphore.acquire()
            try:
                pooled_conn = await self._take_idle(key)
            except BaseException:
                self._semaphore.release()
                raise
        finally:
            self._waiting[key] -= 1

        try:
            if pooled_conn is None:
                pooled_conn = PooledConnection(await factory(), key)
                self._stats["total_created"] += 1
                logger.debug(f"Created new connection for {key}")
            else:
                self._stats["total_reused"] += 1
                logger.debug(
                    f"Reusing connection {key} "
                    f"(age: {pooled_conn.age:.1f}s, uses: {pooled_conn.use_count})"
                )

        except BaseException as e:
            self._semaphore.release()
            if isinstance(e, ProxmoxError) or not isinstance(e, Exception):
                raise
            raise ProxmoxConnectionError(f"Failed to create connection for {key}: {e}") from e

        pooled_conn.mark_used()
        self._in_use[id(pooled_conn.connection)] = pooled_conn
        return pooled_conn.connection

    async def _take_idle(self, key: str) -> PooledConnection[T] | None:
        """Take a usable idle connection, closing the dead ones found on the way."""
        async with self._lock:
            connections = self._connections[key]

            while connections:
                pooled_conn = connections.pop()
                if self._is_usable(pooled_conn):
                    return pooled_conn
                await self._close_connection(pooled_conn.connection)
                self._stats["total_closed"] += 1

        return None

    def _is_usable(self, pooled_conn: PooledConnection[T]) -> bool:
        """Tell whether a connection can be used again."""
        return (
            pooled_conn.is_healthy
            and pooled_conn.idle_time < self.keepalive_timeout
            and (self._is_alive is None or self._is_alive(pooled_conn.connection))
        )

    async def release(self, key: str, connection: T) -> None:
        """
        Give back a connection obtained with acquire().

        It is kept for later use, or closed if it was marked as unhealthy or if
        enough connections are already idle.

        Args:
            key: Connection key
            connection: Connection to release
        """
        pooled_conn = self._in_use.pop(id(connection), None)
        if pooled_conn is None:
            return  # already released

        # The idle time starts now, however long the connection was used
        pooled_conn.last_used_at = time.time()

        try:
            async with self._lock:
                connections = self._connections[key]

                if (
                    not self._closed
                    and self._is_usable(pooled_conn)
                    # The waiting requests will take theirs as soon as they can run
                    and len(connections) < self.max_keepalive + self._waiting[key]
                ):
                    connections.append(pooled_conn)
                    logger.debug(f"Released connection {key} to pool")
                else:
                    await self._close_connection(connection)
                    self._stats["total_evicted"] += 1
                    logger.debug(f"Closed connection {key} instead of keeping it")
        finally:
            self._semaphore.release()

    async def mark_unhealthy(self, key: str, connection: T) -> None:
        """
        Mark a connection as unhealthy: release() will close it.

        Args:
            key: Connection key
            connection: Connection to mark
        """
        pooled_conn = self._in_use.get(id(connection))
        if pooled_conn is not None:
            pooled_conn.mark_unhealthy()
            logger.debug(f"Marked connection {key} as unhealthy")

    @contextlib.asynccontextmanager
    async def connection(
        self,
        key: str,
        factory: Callable[[], Awaitable[T]],
    ) -> AsyncIterator[T]:
        """
        Borrow a connection, and give it back whatever happens.

        The connection is closed instead of reused if the block raises an exception.

        Args:
            key: Unique key for connection grouping
            factory: Async factory function to create new connections
        """
        connection = await self.acquire(key, factory)
        try:
            yield connection
        except BaseException:
            await self.mark_unhealthy(key, connection)
            raise
        finally:
            await self.release(key, connection)

    def get_stats(self) -> dict[str, Any]:
        """
        Get pool statistics.

        Returns:
            Statistics dictionary
        """
        idle_count = sum(len(conns) for conns in self._connections.values())

        return {
            **self._stats,
            "active_connections": len(self._in_use),
            "idle_connections": idle_count,
            "keys_count": len(self._connections),
            "max_connections": self.max_connections,
            "max_keepalive": self.max_keepalive,
        }

    async def _cleanup_loop(self) -> None:
        """Background task to cleanup stale connections."""
        while not self._closed:
            try:
                await asyncio.sleep(self.cleanup_interval)
                await self._cleanup_stale_connections()
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"Error in cleanup loop: {e}", exc_info=True)

    async def _cleanup_stale_connections(self) -> None:
        """Remove stale or unhealthy connections."""
        removed = 0

        async with self._lock:
            for key, connections in list(self._connections.items()):
                # Filter out stale/unhealthy connections
                stale = []
                keep = []

                for pooled_conn in connections:
                    if self._is_usable(pooled_conn):
                        keep.append(pooled_conn)
                    else:
                        stale.append(pooled_conn)

                # Close stale connections
                for pooled_conn in stale:
                    await self._close_connection(pooled_conn.connection)
                    removed += 1

                # Update pool
                if keep:
                    self._connections[key] = keep
                else:
                    del self._connections[key]

        if removed > 0:
            logger.debug(f"Cleaned up {removed} stale connections")
            self._stats["total_closed"] += removed

    async def _close_connection(self, connection: T) -> None:
        """
        Close a connection safely.

        Args:
            connection: Connection to close
        """
        try:
            if hasattr(connection, "close"):
                result = connection.close()
                if inspect.isawaitable(result):
                    await result
        except Exception as e:
            logger.warning(f"Error closing connection: {e}")

    def __repr__(self) -> str:
        """Return string representation."""
        stats = self.get_stats()
        return (
            f"ConnectionPool("
            f"active={stats['active_connections']}, "
            f"max={self.max_connections}, "
            f"created={stats['total_created']}, "
            f"reused={stats['total_reused']})"
        )


def create_pool_from_config(config: PoolConfig) -> ConnectionPool[Any]:
    """
    Create connection pool from configuration.

    Args:
        config: Pool configuration

    Returns:
        ConnectionPool instance
    """
    return ConnectionPool(
        max_connections=config.get("max_connections", 100),
        max_keepalive=config.get("max_keepalive", 10),
        keepalive_timeout=config.get("keepalive_timeout", 300.0),
        ttl_dns_cache=config.get("ttl_dns_cache", 300),
    )


__all__ = [
    "ConnectionPool",
    "PooledConnection",
    "create_pool_from_config",
]
