import time

import pytest

from tools.loader import load

ex = load(__file__)


def elapsed(func, *args):
    start = time.perf_counter()
    result = func(*args)
    return result, time.perf_counter() - start


# ---------- time_call ----------


def test_time_call_measures():
    seconds = ex.time_call(time.sleep, 0.05)
    assert isinstance(seconds, float)
    assert 0.04 <= seconds < 1


def test_time_call_passes_arguments():
    calls = []
    ex.time_call(lambda a, b: calls.append((a, b)), 1, 2)
    assert calls == [(1, 2)]


# ---------- has_duplicates ----------


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([1, 2, 3, 2], True),
        ([1, 2, 3], False),
        ([], False),
        (["a", "a"], True),
        ("abc", False),
    ],
)
def test_has_duplicates(items, expected):
    assert ex.has_duplicates(items) is expected


def test_has_duplicates_is_fast():
    items = list(range(30_000))
    result, seconds = elapsed(ex.has_duplicates, items)
    assert result is False
    assert seconds < 0.5


def test_has_duplicates_works_with_generators():
    assert ex.has_duplicates(n % 10 for n in range(11)) is True


# ---------- join_words ----------


@pytest.mark.parametrize(
    ("words", "expected"),
    [
        (["fast", "code"], "fast code"),
        ([], ""),
        (["one"], "one"),
        (iter("abc"), "a b c"),
    ],
)
def test_join_words(words, expected):
    assert ex.join_words(words) == expected


# ---------- fib ----------


@pytest.mark.parametrize(
    ("n", "expected"), [(0, 0), (1, 1), (2, 1), (10, 55), (20, 6765)]
)
def test_fib_small(n, expected):
    assert ex.fib(n) == expected


def test_fib_is_cached_and_fast():
    assert hasattr(ex.fib, "cache_info"), "decorate fib with functools.lru_cache"
    result, seconds = elapsed(ex.fib, 300)
    assert result == 222232244629420445529739893461909967206666939096499764990979600
    assert seconds < 0.1


# ---------- common_elements ----------


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ([3, 1, 3, 2], [2, 3, 4], [3, 2]),
        ([1, 2], [3, 4], []),
        ([], [1], []),
        ("hello", "world", ["l", "o"]),
    ],
)
def test_common_elements(first, second, expected):
    assert ex.common_elements(first, second) == expected


def test_common_elements_is_fast():
    first = list(range(0, 40_000, 2))
    second = list(range(0, 40_000, 3))
    result, seconds = elapsed(ex.common_elements, first, second)
    assert result == list(range(0, 40_000, 6))
    assert seconds < 0.5


# ---------- benchmark ----------


def test_benchmark_calls_function_number_times():
    calls = []
    average = ex.benchmark(lambda: calls.append(1), 250)
    assert len(calls) == 250
    assert isinstance(average, float)
    assert 0 <= average < 0.01


def test_benchmark_is_average():
    average = ex.benchmark(lambda: time.sleep(0.01), 5)
    assert 0.008 <= average < 0.2


# ---------- two_sum ----------


@pytest.mark.parametrize(
    ("numbers", "target", "expected"),
    [
        ([2, 7, 11, 15], 9, (0, 1)),
        ([3, 2, 4], 6, (1, 2)),
        ([3, 3], 6, (0, 1)),
        ([1, 2, 3], 7, None),
        ([], 0, None),
        ([5], 10, None),
        ([1, 5, 1, 5], 6, (0, 1)),
        ([4, 1, 4, 2, 0], 4, (0, 4)),
        ([-3, 4, 3, 90], 0, (0, 2)),
    ],
)
def test_two_sum(numbers, target, expected):
    assert ex.two_sum(numbers, target) == expected


def test_two_sum_is_fast():
    numbers = list(range(0, 200_000, 2))
    result, seconds = elapsed(ex.two_sum, numbers, -1)
    assert result is None
    assert seconds < 0.5


# ---------- profile_top ----------


def slow_helper():
    total = 0
    for i in range(400_000):
        total += i
    return total


def quick_helper():
    return 1


def main_program():
    quick_helper()
    return slow_helper()


def test_profile_top_finds_bottleneck():
    names = ex.profile_top(main_program, 3)
    assert isinstance(names, list)
    assert len(names) <= 3
    assert names[0] == "slow_helper"


def test_profile_top_n():
    assert len(ex.profile_top(main_program, 1)) == 1
