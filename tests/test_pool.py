import asyncio

import pytest

from proxmoxer import ConnectionError as ProxmoxConnectionError
from proxmoxer.exceptions import AuthenticationError
from proxmoxer.pool import ConnectionPool


class Connection:
    def __init__(self):
        self.closed = False

    def close(self):
        self.closed = True


class AsyncConnection(Connection):
    async def close(self):
        self.closed = True


async def factory():
    return Connection()


@pytest.fixture
async def pool():
    async with ConnectionPool(
        max_connections=3, max_keepalive=2, is_alive=lambda c: not c.closed
    ) as pool:
        yield pool


async def test_reuse(pool):
    async with pool.connection("k", factory) as first:
        pass
    async with pool.connection("k", factory) as second:
        assert second is first
    async with pool.connection("other", factory) as third:
        assert third is not first
    assert pool.get_stats()["total_reused"] == 1


async def test_limit(pool):
    """The limit holds, whatever the number of connections released before."""
    used = most_used = 0

    async def use():
        nonlocal used, most_used
        async with pool.connection("k", factory):
            used += 1
            most_used = max(most_used, used)
            await asyncio.sleep(0)
            used -= 1

    await asyncio.wait_for(asyncio.gather(*(use() for _ in range(30))), 5)
    assert most_used == 3
    assert pool.get_stats()["active_connections"] == 0


async def test_errors_do_not_exhaust_the_pool(pool):
    connections = []
    for _ in range(10):
        with pytest.raises(ValueError, match="x"):
            async with pool.connection("k", factory) as connection:
                connections.append(connection)
                raise ValueError("x")

    assert all(c.closed for c in connections)
    assert len(set(map(id, connections))) == 10


async def test_failed_factory(pool):
    async def failing():
        raise OSError("refused")

    async def unauthorized():
        raise AuthenticationError("denied")

    for _ in range(5):
        with pytest.raises(ProxmoxConnectionError, match="refused"):
            await asyncio.wait_for(pool.acquire("k", failing), 1)
        with pytest.raises(AuthenticationError):
            await asyncio.wait_for(pool.acquire("k", unauthorized), 1)


async def test_cancelled_factory(pool):
    for _ in range(5):
        with pytest.raises(asyncio.TimeoutError):
            await asyncio.wait_for(pool.acquire("k", lambda: asyncio.sleep(10)), 0.01)
    async with pool.connection("k", factory):
        pass


async def test_dead_connection_is_replaced(pool):
    async with pool.connection("k", factory) as first:
        pass
    first.close()
    async with pool.connection("k", factory) as second:
        assert second is not first


async def test_release_twice(pool):
    connection = await pool.acquire("k", factory)
    for _ in range(5):
        await pool.release("k", connection)
    await test_limit(pool)


@pytest.mark.parametrize("cls", [Connection, AsyncConnection])
async def test_close(cls):
    async def create():
        return cls()

    pool = ConnectionPool(max_connections=2)
    idle = await pool.acquire("k", create)
    busy = await pool.acquire("k", create)
    await pool.release("k", idle)

    await pool.close()
    assert idle.closed
    await pool.release("k", busy)
    assert busy.closed
    with pytest.raises(ProxmoxConnectionError):
        await pool.acquire("k", create)


async def test_cleanup():
    async with ConnectionPool(keepalive_timeout=0.05, cleanup_interval=0.05) as pool:
        async with pool.connection("k", factory) as connection:
            await asyncio.sleep(0.1)
        assert not connection.closed
        await asyncio.sleep(0.2)
        assert connection.closed


async def test_connections_are_kept_for_the_waiting_requests():
    """Closing them because enough are idle would only make these requests open new ones."""
    created = []

    async def factory():
        created.append(object())
        return created[-1]

    async with ConnectionPool(max_connections=4, max_keepalive=1) as pool:
        first = [await pool.acquire("host", factory) for _ in range(4)]
        waiting = [asyncio.create_task(pool.acquire("host", factory)) for _ in range(4)]
        await asyncio.sleep(0)

        # All at once, before the waiting requests can take the first one
        for connection in first:
            await pool.release("host", connection)
        second = await asyncio.gather(*waiting)
        assert len(created) == 4
        assert {id(c) for c in second} == {id(c) for c in first}

        # Nobody waits anymore: only max_keepalive connections are kept
        for connection in second:
            await pool.release("host", connection)
        assert pool.get_stats()["idle_connections"] == 1


async def test_cancelled_request_is_not_waiting_anymore():
    async def factory():
        return object()

    async with ConnectionPool(max_connections=2, max_keepalive=0) as pool:
        connections = [await pool.acquire("host", factory) for _ in range(2)]
        waiting = asyncio.create_task(pool.acquire("host", factory))
        await asyncio.sleep(0)
        waiting.cancel()
        await asyncio.gather(waiting, return_exceptions=True)

        for connection in connections:
            await pool.release("host", connection)
        assert pool.get_stats()["idle_connections"] == 0
