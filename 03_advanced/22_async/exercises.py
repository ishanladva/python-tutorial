"""Exercises for topic 22: Async.

Replace each "pass" with your answer, then run:
    pytest 03_advanced/22_async

The tests run your coroutines with asyncio.run().
"""

import asyncio  # noqa: F401 (you will need it below)
from collections.abc import AsyncIterator, Awaitable, Callable, Iterable
from typing import Any

# ---------- Easy ----------


async def greet(name: str, delay: float = 0.0) -> str:
    """Wait `delay` seconds with asyncio.sleep, then return "Hello, <name>!".

    Sample: await greet("Ana") -> "Hello, Ana!"
    """
    # Write your code here.
    pass


async def run_all[T](coros: Iterable[Awaitable[T]]) -> list[T]:
    """Run all awaitables concurrently and return their results in order.

    Use asyncio.gather.

    Sample: await run_all([greet("A", 0.1), greet("B", 0.1)]) takes about 0.1 s
    """
    # Write your code here.
    pass


async def run_blocking[T](func: Callable[..., T], *args: Any) -> T:
    """Run a normal (blocking) function in a thread, without blocking the loop.

    Use asyncio.to_thread.

    Sample: await run_blocking(sum, [1, 2, 3]) -> 6
    """
    # Write your code here.
    pass


# ---------- Medium ----------


async def with_timeout[T](coro: Awaitable[T], seconds: float) -> T | None:
    """Await coro, but give up after `seconds` and return None.

    Use asyncio.timeout (or asyncio.wait_for).

    Sample: await with_timeout(greet("A", 5), 0.1) -> None
    """
    # Write your code here.
    pass


async def limited_gather[T](coros: Iterable[Awaitable[T]], limit: int) -> list[T]:
    """Like gather, but at most `limit` awaitables may run at the same time.

    Use an asyncio.Semaphore. Return the results in input order.

    Sample: await limited_gather(ten_downloads, 3) -> ten results
    """
    # Write your code here.
    pass


async def ticker(count: int, delay: float = 0.0) -> AsyncIterator[int]:
    """Async generator: yield 0, 1, ..., count - 1, sleeping `delay` before each.

    Sample: [i async for i in ticker(3)] -> [0, 1, 2]
    """
    # Write your code here.
    if False:  # this line only makes the stub a valid async generator
        yield 0


# ---------- Hard ----------


async def worker_pool[T, R](
    items: Iterable[T],
    worker: Callable[[T], Awaitable[R]],
    workers: int = 3,
) -> list[R]:
    """Process items with a fixed number of worker tasks and an asyncio.Queue.

    Start `workers` tasks. Each task takes (index, item) pairs from the
    queue, awaits worker(item) and stores the result at that index.
    Return the results in input order. Make sure no worker tasks are left
    running when the function returns.

    Sample: await worker_pool([1, 2, 3], double, workers=2) -> [2, 4, 6]
    """
    # Write your code here.
    pass


async def race[T](coros: Iterable[Awaitable[T]]) -> T:
    """Return the result of whichever awaitable finishes first.

    Wrap each one in a task, wait with return_when=asyncio.FIRST_COMPLETED,
    then cancel every task that is still running. If the first one to finish
    raised an exception, raise it.

    Sample: await race([greet("slow", 1), greet("fast", 0.1)]) -> "Hello, fast!"
    """
    # Write your code here.
    pass
