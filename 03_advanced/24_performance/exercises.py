"""Exercises for topic 24: Performance.

Replace each "pass" with your answer, then run:
    pytest 03_advanced/24_performance

Some tests check speed. A correct but slow answer (for example, O(n^2)
instead of O(n)) will fail them.
"""

import cProfile  # noqa: F401 (you will need it below)
import pstats  # noqa: F401 (you will need it below)
import time  # noqa: F401 (you will need it below)
import timeit  # noqa: F401 (you will need it below)
from collections.abc import Callable, Hashable, Iterable, Sequence
from functools import lru_cache  # noqa: F401 (you will need it below)
from typing import Any

# ---------- Easy ----------


def time_call(func: Callable[..., Any], *args: Any) -> float:
    """Call func(*args) once and return how many seconds it took.

    Use time.perf_counter().

    Sample: time_call(time.sleep, 0.1) -> about 0.1
    """
    # Write your code here.
    pass


def has_duplicates(items: Iterable[Hashable]) -> bool:
    """Return True if any item appears more than once. It must be O(n).

    Sample: has_duplicates([1, 2, 3, 2]) -> True
    """
    # Write your code here.
    pass


def join_words(words: Iterable[str]) -> str:
    """Join words with single spaces. Do not use += in a loop.

    Sample: join_words(["fast", "code"]) -> "fast code"
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def fib(n: int) -> int:
    """Return the n-th Fibonacci number (fib(0) = 0, fib(1) = 1).

    Keep the simple recursive formula, fib(n - 1) + fib(n - 2), but make it
    fast by decorating the function with functools.lru_cache (or cache).

    Sample: fib(10) -> 55, and fib(300) must return instantly
    """
    # Write your code here.
    pass


def common_elements(first: Sequence[Hashable], second: Iterable[Hashable]) -> list[Any]:
    """Return the items of first that also appear in second. It must be O(n + m).

    Keep the order of first and remove duplicates (keep the first occurrence).

    Sample: common_elements([3, 1, 3, 2], [2, 3, 4]) -> [3, 2]
    """
    # Write your code here.
    pass


def benchmark(func: Callable[[], Any], number: int = 1000) -> float:
    """Return the average time of one call to func(), in seconds.

    Use timeit.timeit(func, number=number) and divide by number.

    Sample: benchmark(lambda: sum(range(100)), 1000) -> a small float
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def two_sum(numbers: Sequence[int], target: int) -> tuple[int, int] | None:
    """Find two different positions whose numbers add up to target. O(n).

    Return (i, j) with i < j. If several pairs exist, return the one with
    the smallest j, and for that j the smallest i. Return None if there is
    no pair. Hint: one pass with a dict of the numbers seen so far.

    Sample: two_sum([2, 7, 11, 15], 9) -> (0, 1)
    """
    # Write your code here.
    pass


def profile_top(func: Callable[[], Any], n: int = 3) -> list[str]:
    """Profile func() and return the names of the n slowest functions.

    Use cProfile.Profile().runcall(func), then pstats.Stats(profiler).
    Sort by "tottime" (time spent inside the function itself), slowest
    first. Stats.get_stats_profile().func_profiles maps function names to
    objects with a .tottime attribute.

    Sample: "slow_helper" in profile_top(main) -> True
    """
    # Write your code here.
    pass
