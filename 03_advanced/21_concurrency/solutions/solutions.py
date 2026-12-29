"""Solutions for topic 21: Concurrency.

Try the exercises yourself before you read these.
"""

import queue
import threading
from collections.abc import Callable, Iterable, Sequence
from concurrent.futures import (
    FIRST_COMPLETED,
    ProcessPoolExecutor,
    ThreadPoolExecutor,
    wait,
)
from typing import Any

# ---------- Easy ----------


def run_in_thread[T](func: Callable[..., T], *args: Any) -> T:
    """Run func(*args) in a new thread and return its result."""
    results: list[T] = []

    def target() -> None:
        results.append(func(*args))

    thread = threading.Thread(target=target)
    thread.start()
    thread.join()
    return results[0]


def parallel_map[T, R](
    func: Callable[[T], R], items: Iterable[T], workers: int = 4
) -> list[R]:
    """Apply func to every item using a thread pool."""
    with ThreadPoolExecutor(max_workers=workers) as pool:
        # map() keeps the input order, whatever order the work finishes in.
        return list(pool.map(func, items))


class SafeCounter:
    """A counter that many threads can increment at the same time."""

    def __init__(self) -> None:
        self._value = 0
        self._lock = threading.Lock()

    def increment(self, amount: int = 1) -> None:
        # "+=" is read, add, write: the lock makes those three steps atomic.
        with self._lock:
            self._value += amount

    @property
    def value(self) -> int:
        with self._lock:
            return self._value


# ---------- Medium ----------


def run_all(funcs: Sequence[Callable[[], Any]], workers: int = 4) -> list[Any]:
    """Run functions concurrently; return results or exceptions in order."""
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(func) for func in funcs]
    # Leaving the "with" block waited for every future to finish.
    results: list[Any] = []
    for future in futures:
        error = future.exception()
        results.append(error if error is not None else future.result())
    return results


def first_completed(funcs: Sequence[Callable[[], Any]]) -> Any:
    """Return the result of whichever function finishes first."""
    pool = ThreadPoolExecutor(max_workers=len(funcs))
    try:
        futures = [pool.submit(func) for func in funcs]
        done, _ = wait(futures, return_when=FIRST_COMPLETED)
        return next(iter(done)).result()
    finally:
        # Do not wait for the slower ones. They finish in the background.
        pool.shutdown(wait=False, cancel_futures=True)


def producer_consumer[T, R](
    items: Iterable[T], worker: Callable[[T], R], workers: int = 3
) -> list[R]:
    """Process items with worker threads that read from a queue."""
    tasks: queue.Queue[T | None] = queue.Queue()
    results: list[R] = []
    lock = threading.Lock()

    def consume() -> None:
        while True:
            item = tasks.get()
            if item is None:
                return
            result = worker(item)
            with lock:
                results.append(result)

    threads = [threading.Thread(target=consume) for _ in range(workers)]
    for thread in threads:
        thread.start()
    for item in items:
        tasks.put(item)
    for _ in threads:
        tasks.put(None)  # one stop signal per thread
    for thread in threads:
        thread.join()
    return results


# ---------- Hard ----------


def cpu_parallel_map[T, R](
    func: Callable[[T], R], items: Iterable[T], workers: int = 2
) -> list[R]:
    """Apply func to every item in parallel processes."""
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(func, items))


def run_with_timeout[T](func: Callable[[], T], timeout: float) -> T:
    """Run func() in a thread and wait at most `timeout` seconds."""
    pool = ThreadPoolExecutor(max_workers=1)
    try:
        # result() raises TimeoutError, or re-raises func's own exception.
        return pool.submit(func).result(timeout=timeout)
    finally:
        pool.shutdown(wait=False)
