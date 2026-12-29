"""Examples for topic 22: Async.

Run this file with: python examples.py
"""

import asyncio
import time
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager


async def fake_fetch(name: str, seconds: float = 0.3) -> str:
    """Pretend to download something."""
    await asyncio.sleep(seconds)
    return f"{name} done"


async def demo_sequential_vs_gather() -> None:
    print("--- Sequential vs gather ---")
    start = time.perf_counter()
    for name in ["a", "b", "c"]:
        await fake_fetch(name)
    print(f"One after another: {time.perf_counter() - start:.2f} s")

    start = time.perf_counter()
    results = await asyncio.gather(*(fake_fetch(name) for name in ["a", "b", "c"]))
    print(f"gather: {results} in {time.perf_counter() - start:.2f} s")


async def demo_tasks() -> None:
    print("--- Tasks and TaskGroup ---")
    task = asyncio.create_task(fake_fetch("background", 0.2))
    print("Task started; doing other work meanwhile...")
    print("Task result:", await task)

    async with asyncio.TaskGroup() as group:
        first = group.create_task(fake_fetch("x", 0.1))
        second = group.create_task(fake_fetch("y", 0.2))
    print("TaskGroup results:", first.result(), second.result())


async def demo_timeout_and_cancel() -> None:
    print("--- Timeouts and cancellation ---")
    try:
        async with asyncio.timeout(0.1):
            await fake_fetch("slow", 5)
    except TimeoutError:
        print("Timed out after 0.1 s")

    async def stubborn() -> None:
        try:
            await asyncio.sleep(10)
        finally:
            print("Clean-up runs even when cancelled")

    task = asyncio.create_task(stubborn())
    await asyncio.sleep(0.05)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("Task was cancelled")


async def demo_semaphore() -> None:
    print("--- Limiting concurrency with a Semaphore ---")
    semaphore = asyncio.Semaphore(2)
    running = 0
    most = 0

    async def limited(name: str) -> str:
        nonlocal running, most
        async with semaphore:
            running += 1
            most = max(most, running)
            result = await fake_fetch(name, 0.1)
            running -= 1
            return result

    await asyncio.gather(*(limited(str(i)) for i in range(6)))
    print("Most tasks running at once:", most)


async def demo_queue_workers() -> None:
    print("--- Queue with worker tasks ---")
    queue: asyncio.Queue[int] = asyncio.Queue()
    results: list[int] = []

    async def worker() -> None:
        while True:
            n = await queue.get()
            try:
                await asyncio.sleep(0.01)
                results.append(n * n)
            finally:
                queue.task_done()

    workers = [asyncio.create_task(worker()) for _ in range(3)]
    for n in range(10):
        queue.put_nowait(n)
    await queue.join()  # wait until every item is processed
    for task in workers:
        task.cancel()
    print("Squares:", sorted(results))


def blocking_work() -> str:
    time.sleep(0.2)  # a normal, blocking function
    return "blocking work done"


async def demo_to_thread() -> None:
    print("--- Blocking code in a thread ---")
    start = time.perf_counter()
    results = await asyncio.gather(
        asyncio.to_thread(blocking_work),
        asyncio.to_thread(blocking_work),
        fake_fetch("async", 0.2),
    )
    print(results, f"in {time.perf_counter() - start:.2f} s")


async def ticker(count: int, delay: float) -> AsyncIterator[int]:
    """An async generator."""
    for i in range(count):
        await asyncio.sleep(delay)
        yield i


@asynccontextmanager
async def connection(name: str) -> AsyncIterator[str]:
    """An async context manager that pretends to open a connection."""
    await asyncio.sleep(0.01)
    print(f"open {name}")
    try:
        yield name
    finally:
        await asyncio.sleep(0.01)
        print(f"close {name}")


async def demo_async_for_and_with() -> None:
    print("--- async for and async with ---")
    async for value in ticker(3, 0.05):
        print("tick", value)
    async with connection("db") as conn:
        print("using", conn)


async def main() -> None:
    await demo_sequential_vs_gather()
    await demo_tasks()
    await demo_timeout_and_cancel()
    await demo_semaphore()
    await demo_queue_workers()
    await demo_to_thread()
    await demo_async_for_and_with()


if __name__ == "__main__":
    asyncio.run(main())
