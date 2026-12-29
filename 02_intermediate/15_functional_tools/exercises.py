"""Exercises for topic 15: Functional tools.

Replace each "pass" with your answer, then run:
    pytest 02_intermediate/15_functional_tools
"""

from functools import partial, reduce  # noqa: F401 (you will need these)

# ---------- Easy ----------


def sort_by_length(words):
    """Sort words from shortest to longest. Use sorted() with key.

    Words with the same length keep their original order.

    Input: a list of strings.
    Output: a new sorted list.
    Sample: sort_by_length(["ccc", "a", "bb"]) -> ["a", "bb", "ccc"]
    """
    # Write your code here.
    pass


def only_positive(numbers):
    """Keep only the numbers above zero. Use filter().

    Input: a list of numbers.
    Output: a list of the positive numbers, in order.
    Sample: only_positive([3, -1, 0, 2]) -> [3, 2]
    """
    # Write your code here.
    pass


def to_upper_all(words):
    """Turn every word into uppercase. Use map().

    Input: a list of strings.
    Output: a list of uppercase strings.
    Sample: to_upper_all(["a", "Bc"]) -> ["A", "BC"]
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def sort_people(people):
    """Sort people by age (youngest first), then by name (A to Z).

    Input: a list of dicts with the keys "name" and "age".
    Output: a new sorted list.
    Sample: sort_people([{"name": "Cy", "age": 30}, {"name": "Al", "age": 30},
                         {"name": "Bo", "age": 25}])
        -> Bo (25), Al (30), Cy (30)
    """
    # Write your code here.
    pass


def product(numbers):
    """Multiply all numbers together. Use functools.reduce.

    Input: a list of numbers.
    Output: their product. The product of an empty list is 1.
    Sample: product([2, 3, 4]) -> 24
    """
    # Write your code here.
    pass


def power_of(exponent):
    """Return a function that raises its argument to a fixed exponent.

    Use functools.partial with the built-in pow(base, exp).

    Input: a whole number exponent.
    Output: a function f where f(base) == base ** exponent.
    Sample: power_of(3)(2) -> 8
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def pipeline(*funcs):
    """Combine functions into one, applied from left to right.

    Use functools.reduce. pipeline() with no functions returns its input
    unchanged.

    Input: any number of one-argument functions.
    Output: a function p where p(x) == funcs[-1](...funcs[1](funcs[0](x))).
    Sample: pipeline(str.strip, str.upper)("  hi ") -> "HI"
    """
    # Write your code here.
    pass


def count_by(items, key):
    """Count items by the result of a key function.

    Input: an iterable and a one-argument function.
    Output: a dict {key(item): number of items with that key}, with keys in
    the order they first appear.
    Sample: count_by(["apple", "avocado", "banana"], lambda w: w[0])
        -> {"a": 2, "b": 1}
    """
    # Write your code here.
    pass
