"""Solutions for topic 22: Async.

Try the exercises yourself before you read these.
"""

import asyncio
from collections.abc import AsyncIterator, Awaitable, Callable, Iterable
from typing import Any

# ---------- Easy ----------


async def greet(name: str, delay: float = 0.0) -> str:
    """Wait, then return a greeting."""
    await asyncio.sleep(delay)
    return f"Hello, {name}!"


async def run_all[T](coros: Iterable[Awaitable[T]]) -> list[T]:
    """Run all awaitables concurrently and return their results in order."""
    return list(await asyncio.gather(*coros))


async def run_blocking[T](func: Callable[..., T], *args: Any) -> T:
    """Run a blocking function in a thread."""
    return await asyncio.to_thread(func, *args)


# ---------- Medium ----------


async def with_timeout[T](coro: Awaitable[T], seconds: float) -> T | None:
    """Await coro, but give up after `seconds` and return None."""
    try:
        async with asyncio.timeout(seconds):
            return await coro
    except TimeoutError:
        return None


async def limited_gather[T](coros: Iterable[Awaitable[T]], limit: int) -> list[T]:
    """Like gather, but with at most `limit` running at the same time."""
    semaphore = asyncio.Semaphore(limit)

    async def run_one(coro: Awaitable[T]) -> T:
        async with semaphore:
            return await coro

    # gather keeps the input order; the semaphore limits how many run.
    return list(await asyncio.gather(*(run_one(coro) for coro in coros)))


async def ticker(count: int, delay: float = 0.0) -> AsyncIterator[int]:
    """Async generator: yield 0, 1, ..., count - 1."""
    for i in range(count):
        await asyncio.sleep(delay)
        yield i


# ---------- Hard ----------


async def worker_pool[T, R](
    items: Iterable[T],
    worker: Callable[[T], Awaitable[R]],
    workers: int = 3,
) -> list[R]:
    """Process items with a fixed number of worker tasks and a queue."""
    queue: asyncio.Queue[tuple[int, T]] = asyncio.Queue()
    for pair in enumerate(items):
        queue.put_nowait(pair)
    results: dict[int, R] = {}

    async def run_worker() -> None:
        # Every item is already in the queue, so stop when it is empty.
        while not queue.empty():
            index, item = queue.get_nowait()
            results[index] = await worker(item)

    # The TaskGroup waits for all workers, and cancels the rest if one fails.
    async with asyncio.TaskGroup() as group:
        for _ in range(workers):
            group.create_task(run_worker())
    return [results[i] for i in range(len(results))]


async def race[T](coros: Iterable[Awaitable[T]]) -> T:
    """Return the result of whichever awaitable finishes first."""
    tasks = [asyncio.ensure_future(coro) for coro in coros]
    try:
        done, _ = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        return next(iter(done)).result()  # re-raises the task's exception
    finally:
        for task in tasks:
            task.cancel()  # does nothing for tasks that already finished
        await asyncio.gather(*tasks, return_exceptions=True)
