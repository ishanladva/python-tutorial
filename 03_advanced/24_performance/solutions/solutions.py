"""Solutions for topic 24: Performance.

Try the exercises yourself before you read these.
"""

import cProfile
import pstats
import time
import timeit
from collections.abc import Callable, Hashable, Iterable, Sequence
from functools import cache
from typing import Any

# ---------- Easy ----------


def time_call(func: Callable[..., Any], *args: Any) -> float:
    """Call func(*args) once and return how many seconds it took."""
    start = time.perf_counter()
    func(*args)
    return time.perf_counter() - start


def has_duplicates(items: Iterable[Hashable]) -> bool:
    """Return True if any item appears more than once."""
    seen = set()
    for item in items:
        if item in seen:  # O(1) on average
            return True
        seen.add(item)
    return False


def join_words(words: Iterable[str]) -> str:
    """Join words with single spaces."""
    return " ".join(words)


# ---------- Medium ----------


@cache  # the same as @lru_cache(maxsize=None)
def fib(n: int) -> int:
    """Return the n-th Fibonacci number."""
    # Each fib(k) is computed once; later calls come from the cache.
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def common_elements(first: Sequence[Hashable], second: Iterable[Hashable]) -> list[Any]:
    """Return the items of first that also appear in second."""
    wanted = set(second)  # O(m), once
    seen = set()
    result = []
    for item in first:  # O(n), with O(1) lookups
        if item in wanted and item not in seen:
            seen.add(item)
            result.append(item)
    return result


def benchmark(func: Callable[[], Any], number: int = 1000) -> float:
    """Return the average time of one call to func(), in seconds."""
    return timeit.timeit(func, number=number) / number


# ---------- Hard ----------


def two_sum(numbers: Sequence[int], target: int) -> tuple[int, int] | None:
    """Find two different positions whose numbers add up to target."""
    first_index: dict[int, int] = {}
    for j, number in enumerate(numbers):
        partner = target - number
        if partner in first_index:
            return first_index[partner], j
        # Keep only the first position of each number: the smallest i.
        if number not in first_index:
            first_index[number] = j
    return None


def profile_top(func: Callable[[], Any], n: int = 3) -> list[str]:
    """Profile func() and return the names of the n slowest functions."""
    profiler = cProfile.Profile()
    profiler.runcall(func)
    profiles = pstats.Stats(profiler).get_stats_profile().func_profiles
    ranked = sorted(profiles.items(), key=lambda item: item[1].tottime, reverse=True)
    return [name for name, _ in ranked[:n]]
