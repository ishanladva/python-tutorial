"""Examples for topic 21: Concurrency.

Run this file with: python examples.py

All code runs inside main(), protected by if __name__ == "__main__":.
Worker processes re-import this file, and the guard stops them from running
the examples again.
"""

import queue
import threading
import time
from concurrent.futures import (
    ProcessPoolExecutor,
    ThreadPoolExecutor,
    as_completed,
)


def fake_download(name: str, seconds: float = 0.3) -> str:
    """Pretend to download something (I/O-bound: we just wait)."""
    time.sleep(seconds)
    return f"{name} done"


def count_primes(limit: int) -> int:
    """Count primes below limit (CPU-bound: pure computation)."""
    count = 0
    for n in range(2, limit):
        if all(n % d for d in range(2, int(n**0.5) + 1)):
            count += 1
    return count


def demo_threads() -> None:
    print("--- Threads for waiting ---")
    start = time.perf_counter()
    for i in range(4):
        fake_download(f"file{i}")
    print(f"One after another: {time.perf_counter() - start:.2f} s")

    start = time.perf_counter()
    threads = [
        threading.Thread(target=fake_download, args=(f"file{i}",)) for i in range(4)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(f"With 4 threads:    {time.perf_counter() - start:.2f} s")


def demo_race_condition() -> None:
    print("--- Race conditions and locks ---")
    counter = {"value": 0}
    lock = threading.Lock()

    def unsafe() -> None:
        for _ in range(10_000):
            value = counter["value"]
            time.sleep(0)  # give other threads a chance to run right here
            counter["value"] = value + 1

    def safe() -> None:
        for _ in range(10_000):
            with lock:
                counter["value"] += 1

    for name, func in [("without a lock", unsafe), ("with a lock", safe)]:
        counter["value"] = 0
        threads = [threading.Thread(target=func) for _ in range(4)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        print(f"{name}: {counter['value']} (expected 40000)")


def demo_queue() -> None:
    print("--- Producer and consumer with a queue ---")
    tasks: queue.Queue[int | None] = queue.Queue()
    results: list[int] = []

    def worker() -> None:
        while True:
            item = tasks.get()
            if item is None:  # sentinel: time to stop
                break
            results.append(item * item)

    workers = [threading.Thread(target=worker) for _ in range(3)]
    for thread in workers:
        thread.start()
    for n in range(10):
        tasks.put(n)
    for _ in workers:
        tasks.put(None)  # one stop signal per worker
    for thread in workers:
        thread.join()
    print("Squares:", sorted(results))


def demo_executors() -> None:
    print("--- ThreadPoolExecutor ---")
    names = ["a", "b", "c", "d", "e"]
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=5) as pool:
        print(list(pool.map(fake_download, names)))
    print(f"map took {time.perf_counter() - start:.2f} s")

    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {
            pool.submit(fake_download, n, 0.1 * i): n for i, n in enumerate("xyz")
        }
        for future in as_completed(futures):
            print("finished first:", future.result())

    with ThreadPoolExecutor() as pool:
        future = pool.submit(fake_download, "slow", 1.0)
        try:
            future.result(timeout=0.1)
        except TimeoutError:
            print("Stopped waiting after 0.1 s (the thread keeps running)")


def demo_processes() -> None:
    print("--- Threads vs processes for computation ---")
    limits = [80_000] * 4
    for name, executor_class in [
        ("threads", ThreadPoolExecutor),
        ("processes", ProcessPoolExecutor),
    ]:
        start = time.perf_counter()
        with executor_class(max_workers=4) as pool:
            results = list(pool.map(count_primes, limits))
        print(f"{name:>9}: {results[0]} primes, {time.perf_counter() - start:.2f} s")
    print("Threads share one GIL, so they compute one at a time. Processes run")
    print("in parallel, but only win when the work pays for starting them.")


def main() -> None:
    demo_threads()
    demo_race_condition()
    demo_queue()
    demo_executors()
    demo_processes()


if __name__ == "__main__":
    main()
