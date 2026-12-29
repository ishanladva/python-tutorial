"""Exercises for topic 16: Iterators and generators.

Replace each "pass" with your answer, then run:
    pytest 02_intermediate/16_iterators_generators

Functions marked "generator" must use yield.
"""

from itertools import islice  # noqa: F401 (you will need it below)

# ---------- Easy ----------


def countdown(n):
    """Generator: yield n, n - 1, ..., 1.

    Input: a whole number n.
    Output: a generator. For n <= 0 it yields nothing.
    Sample: list(countdown(3)) -> [3, 2, 1]
    """
    # Write your code here.
    pass


def take(iterable, n):
    """Return the first n items of any iterable as a list.

    It must work with infinite iterators. Hint: itertools.islice.

    Input: an iterable and a whole number n, 0 or more.
    Output: a list with at most n items.
    Sample: take("hello", 2) -> ["h", "e"]
    """
    # Write your code here.
    pass


def fibonacci():
    """Generator: yield the Fibonacci numbers 0, 1, 1, 2, 3, 5, ... forever.

    Input: nothing.
    Output: an infinite generator.
    Sample: take(fibonacci(), 6) -> [0, 1, 1, 2, 3, 5]
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def chunked(iterable, size):
    """Generator: yield lists of size items. The last list may be shorter.

    Raise ValueError if size is less than 1 (it is fine if this only happens
    when the generator starts).

    Input: an iterable and a whole number size.
    Output: a generator of lists.
    Sample: list(chunked([1, 2, 3, 4, 5], 2)) -> [[1, 2], [3, 4], [5]]
    """
    # Write your code here.
    pass


def running_total(numbers):
    """Generator: yield the running total after each number.

    Input: an iterable of numbers.
    Output: a generator.
    Sample: list(running_total([1, 2, 3])) -> [1, 3, 6]
    """
    # Write your code here.
    pass


class Repeat:
    """An iterator class that returns the same value a number of times.

    Implement __iter__ and __next__ (do not use yield here).

    Repeat(value, times)
    Sample: list(Repeat("x", 3)) -> ["x", "x", "x"]
    """

    # Write your code here.
    pass


# ---------- Hard ----------


def flatten(nested):
    """Generator: yield every item from nested lists and tuples, at any depth.

    Use yield from. Strings are items, not containers: do not split them.

    Input: a list or tuple that may contain more lists and tuples.
    Output: a generator of the non-list, non-tuple items, in order.
    Sample: list(flatten([1, [2, (3, [4])], "ab"])) -> [1, 2, 3, 4, "ab"]
    """
    # Write your code here.
    pass


def unique_everseen(iterable):
    """Generator: yield items that have not been seen before, in order.

    It must be lazy, so it also works on infinite iterators.

    Input: an iterable of hashable items.
    Output: a generator.
    Sample: list(unique_everseen("abracadabra")) -> ["a", "b", "r", "c", "d"]
    """
    # Write your code here.
    pass
