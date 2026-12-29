import inspect
from itertools import count, islice

import pytest

from tools.loader import load

ex = load(__file__)


# ---------- countdown ----------


def test_countdown_is_generator():
    assert inspect.isgenerator(ex.countdown(3))


@pytest.mark.parametrize(
    ("n", "expected"), [(3, [3, 2, 1]), (1, [1]), (0, []), (-2, [])]
)
def test_countdown(n, expected):
    assert list(ex.countdown(n)) == expected


# ---------- take ----------


@pytest.mark.parametrize(
    ("iterable", "n", "expected"),
    [("hello", 2, ["h", "e"]), ([1, 2], 5, [1, 2]), ([1, 2], 0, []), ((), 3, [])],
)
def test_take(iterable, n, expected):
    assert ex.take(iterable, n) == expected


def test_take_infinite():
    assert ex.take(count(10), 3) == [10, 11, 12]


def test_take_leaves_rest_of_iterator():
    iterator = iter([1, 2, 3, 4])
    assert ex.take(iterator, 2) == [1, 2]
    assert list(iterator) == [3, 4]


# ---------- fibonacci ----------


def test_fibonacci_is_generator():
    assert inspect.isgenerator(ex.fibonacci())


def test_fibonacci_first_values():
    assert list(islice(ex.fibonacci(), 10)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_fibonacci_is_infinite():
    gen = ex.fibonacci()
    for _ in range(100):
        value = next(gen)
    assert value == 218922995834555169026


# ---------- chunked ----------


def test_chunked_is_generator():
    assert inspect.isgenerator(ex.chunked([1], 1))


@pytest.mark.parametrize(
    ("items", "size", "expected"),
    [
        ([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]),
        ([1, 2, 3, 4], 2, [[1, 2], [3, 4]]),
        ([1, 2], 5, [[1, 2]]),
        ([], 3, []),
        ("abc", 1, [["a"], ["b"], ["c"]]),
    ],
)
def test_chunked(items, size, expected):
    assert list(ex.chunked(items, size)) == expected


def test_chunked_is_lazy():
    first = next(ex.chunked(count(), 3))
    assert first == [0, 1, 2]


@pytest.mark.parametrize("size", [0, -1])
def test_chunked_invalid_size(size):
    with pytest.raises(ValueError):
        list(ex.chunked([1, 2], size))


# ---------- running_total ----------


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [([1, 2, 3], [1, 3, 6]), ([], []), ([5], [5]), ([1, -1, 1], [1, 0, 1])],
)
def test_running_total(numbers, expected):
    assert list(ex.running_total(numbers)) == expected


def test_running_total_is_lazy():
    assert list(islice(ex.running_total(count(1)), 4)) == [1, 3, 6, 10]


# ---------- Repeat ----------


def test_repeat():
    assert list(ex.Repeat("x", 3)) == ["x", "x", "x"]


def test_repeat_zero_times():
    assert list(ex.Repeat("x", 0)) == []


def test_repeat_is_an_iterator():
    repeat = ex.Repeat(7, 2)
    assert iter(repeat) is repeat
    assert next(repeat) == 7
    assert next(repeat) == 7
    with pytest.raises(StopIteration):
        next(repeat)


def test_repeat_does_not_use_yield():
    assert not inspect.isgeneratorfunction(ex.Repeat.__next__)


# ---------- flatten ----------


@pytest.mark.parametrize(
    ("nested", "expected"),
    [
        ([1, [2, (3, [4])], "ab"], [1, 2, 3, 4, "ab"]),
        ([], []),
        ([[[]]], []),
        ([1, 2, 3], [1, 2, 3]),
        ((["a", ("b",)], "cd"), ["a", "b", "cd"]),
    ],
)
def test_flatten(nested, expected):
    assert list(ex.flatten(nested)) == expected


def test_flatten_is_generator():
    assert inspect.isgenerator(ex.flatten([1]))


def test_flatten_deep():
    nested = [0]
    for i in range(1, 50):
        nested = [nested, i]
    assert list(ex.flatten(nested)) == list(range(50))


# ---------- unique_everseen ----------


def test_unique_everseen():
    assert list(ex.unique_everseen("abracadabra")) == ["a", "b", "r", "c", "d"]


def test_unique_everseen_empty():
    assert list(ex.unique_everseen([])) == []


def test_unique_everseen_is_lazy():
    numbers = (n % 5 for n in count())
    assert list(islice(ex.unique_everseen(numbers), 5)) == [0, 1, 2, 3, 4]


def test_unique_everseen_keeps_first_occurrence_order():
    assert list(ex.unique_everseen([3, 1, 3, 2, 1])) == [3, 1, 2]
