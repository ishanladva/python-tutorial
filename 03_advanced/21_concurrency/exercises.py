"""Exercises for topic 21: Concurrency.

Replace each "pass" with your answer, then run:
    pytest 03_advanced/21_concurrency
"""

import queue  # noqa: F401 (you will need it below)
import threading  # noqa: F401 (you will need it below)
from collections.abc import Callable, Iterable, Sequence
from concurrent.futures import (  # noqa: F401 (you will need these)
    FIRST_COMPLETED,
    ProcessPoolExecutor,
    ThreadPoolExecutor,
    wait,
)
from typing import Any

# ---------- Easy ----------


def run_in_thread[T](func: Callable[..., T], *args: Any) -> T:
    """Run func(*args) in a new threading.Thread and return its result.

    Start the thread, wait for it with join(), then return the result.
    Hint: the thread's target can store the result in a list or dict.

    Sample: run_in_thread(pow, 2, 10) -> 1024
    """
    # Write your code here.
    pass


def parallel_map[T, R](
    func: Callable[[T], R], items: Iterable[T], workers: int = 4
) -> list[R]:
    """Apply func to every item using a ThreadPoolExecutor.

    Return the results in the same order as the items.

    Sample: parallel_map(len, ["a", "bbb"]) -> [1, 3]
    """
    # Write your code here.
    pass


class SafeCounter:
    """A counter that many threads can increment at the same time.

    SafeCounter()
        increment(amount=1) -> None   protected by a threading.Lock
        value                          a read-only property

    Sample: 8 threads x 10_000 increments -> value == 80_000
    """

    # Write your code here.
    pass


# ---------- Medium ----------


def run_all(funcs: Sequence[Callable[[], Any]], workers: int = 4) -> list[Any]:
    """Run zero-argument functions concurrently in a thread pool.

    Return one entry per function, in the same order. If a function raises,
    put the exception object in its place instead of a result.

    Sample: run_all([lambda: 1, lambda: 1 / 0]) -> [1, ZeroDivisionError(...)]
    """
    # Write your code here.
    pass


def first_completed(funcs: Sequence[Callable[[], Any]]) -> Any:
    """Run all functions concurrently and return the first result to finish.

    Use one thread per function, submit them all, and wait with
    return_when=FIRST_COMPLETED. Do not wait for the slower functions
    before returning (hint: shutdown(wait=False)).

    Sample: first_completed([slow_answer, fast_answer]) -> the fast answer
    """
    # Write your code here.
    pass


def producer_consumer[T, R](
    items: Iterable[T], worker: Callable[[T], R], workers: int = 3
) -> list[R]:
    """Process items with worker threads that read from a queue.Queue.

    Start `workers` threads. Each thread takes items from the queue, calls
    worker(item) and stores the result. Put every item in the queue, then
    one None per thread as a stop signal. Join all threads.
    Return the results (in any order).

    Sample: sorted(producer_consumer([1, 2, 3], lambda n: n * 10)) -> [10, 20, 30]
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def cpu_parallel_map[T, R](
    func: Callable[[T], R], items: Iterable[T], workers: int = 2
) -> list[R]:
    """Apply func to every item in parallel processes (ProcessPoolExecutor).

    func must be picklable (a top-level or built-in function). Return the
    results in input order.

    Sample: cpu_parallel_map(math.factorial, [5, 10]) -> [120, 3628800]
    """
    # Write your code here.
    pass


def run_with_timeout[T](func: Callable[[], T], timeout: float) -> T:
    """Run func() in a worker thread and wait at most `timeout` seconds.

    Return the result, or raise TimeoutError if it takes too long.
    Exceptions raised by func must reach the caller unchanged.
    Do not block until a slow func finishes (hint: shutdown(wait=False)).

    Sample: run_with_timeout(lambda: 42, 1.0) -> 42
    """
    # Write your code here.
    pass
