"""Examples for topic 24: Performance.

Run this file with: python examples.py
"""

import cProfile
import heapq
import io
import pstats
import random
import time
import timeit
import tracemalloc
from collections import deque
from functools import cache

# ---------- perf_counter ----------

start = time.perf_counter()
total = sum(range(5_000_000))
print(f"sum of 5 million numbers: {time.perf_counter() - start:.3f} s")

# ---------- timeit: list vs set membership ----------

numbers = list(range(100_000))
numbers_set = set(numbers)
list_time = timeit.timeit(lambda: 99_999 in numbers, number=200)
set_time = timeit.timeit(lambda: 99_999 in numbers_set, number=200)
print(f"'in' a list: {list_time:.4f} s, 'in' a set: {set_time:.6f} s")

# ---------- An O(n * m) algorithm vs O(n + m) ----------

rng = random.Random(1)
a = [rng.randrange(50_000) for _ in range(5_000)]
b = [rng.randrange(50_000) for _ in range(5_000)]

start = time.perf_counter()
slow = [x for x in a if x in b]
slow_time = time.perf_counter() - start

start = time.perf_counter()
b_set = set(b)
fast = [x for x in a if x in b_set]
fast_time = time.perf_counter() - start
print(
    f"common items: list {slow_time:.3f} s, set {fast_time:.4f} s, same: {slow == fast}"
)

# ---------- Building strings ----------


def build_with_plus(n: int) -> str:
    text = ""
    for i in range(n):
        text += str(i)
    return text


def build_with_join(n: int) -> str:
    return "".join(str(i) for i in range(n))


print("+= :", round(timeit.timeit(lambda: build_with_plus(10_000), number=20), 4), "s")
print("join:", round(timeit.timeit(lambda: build_with_join(10_000), number=20), 4), "s")

# ---------- The right data structure ----------

queue_list = list(range(20_000))
queue_deque = deque(range(20_000))
list_pop = timeit.timeit(
    lambda: queue_list.pop(0) if queue_list else None, number=10_000
)
deque_pop = timeit.timeit(
    lambda: queue_deque.popleft() if queue_deque else None, number=10_000
)
print(f"pop from the front: list {list_pop:.4f} s, deque {deque_pop:.4f} s")

values = [rng.random() for _ in range(200_000)]
print("3 smallest with heapq:", [round(v, 6) for v in heapq.nsmallest(3, values)])

# ---------- Caching ----------


def slow_fib(n: int) -> int:
    return n if n < 2 else slow_fib(n - 1) + slow_fib(n - 2)


@cache  # the same as @lru_cache(maxsize=None)
def fast_fib(n: int) -> int:
    return n if n < 2 else fast_fib(n - 1) + fast_fib(n - 2)


start = time.perf_counter()
slow_fib(27)
print(f"fib(27) without cache: {time.perf_counter() - start:.3f} s")
start = time.perf_counter()
fast_fib(300)
print(f"fib(300) with cache:   {time.perf_counter() - start:.5f} s")
print(fast_fib.cache_info())

# ---------- Profiling ----------


def parse(lines: list[str]) -> list[int]:
    return [int(line) for line in lines]


def slow_dedupe(values: list[int]) -> list[int]:
    result: list[int] = []
    for value in values:
        if value not in result:  # O(n) inside a loop: the bottleneck
            result.append(value)
    return result


def pipeline() -> int:
    lines = [str(rng.randrange(2_000)) for _ in range(5_000)]
    return len(slow_dedupe(parse(lines)))


profiler = cProfile.Profile()
profiler.runcall(pipeline)
output = io.StringIO()
pstats.Stats(profiler, stream=output).sort_stats("tottime").print_stats(3)
print("Top functions by tottime:")
for line in output.getvalue().splitlines():
    if "examples.py" in line:
        print("  ", line.strip())

# ---------- Memory ----------

tracemalloc.start()
as_list = [n * n for n in range(200_000)]
_, list_peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

tracemalloc.start()
as_sum = sum(n * n for n in range(200_000))
_, generator_peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(
    f"peak memory: list {list_peak / 1e6:.1f} MB, "
    f"generator {generator_peak / 1e6:.3f} MB"
)
