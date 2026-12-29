"""Solutions for topic 15: Functional tools.

Try the exercises yourself before you read these.
"""

import operator
from functools import partial, reduce

# ---------- Easy ----------


def sort_by_length(words):
    """Sort words from shortest to longest."""
    # sorted() is stable, so equal lengths keep their order.
    return sorted(words, key=len)


def only_positive(numbers):
    """Keep only the numbers above zero."""
    return list(filter(lambda n: n > 0, numbers))


def to_upper_all(words):
    """Turn every word into uppercase."""
    # str.upper is the method itself, so no lambda is needed.
    return list(map(str.upper, words))


# ---------- Medium ----------


def sort_people(people):
    """Sort people by age, then by name."""
    # A tuple key compares age first, then name for equal ages.
    return sorted(people, key=lambda person: (person["age"], person["name"]))


def product(numbers):
    """Multiply all numbers together."""
    # The initial value 1 is also the answer for an empty list.
    return reduce(operator.mul, numbers, 1)


def power_of(exponent):
    """Return a function that raises its argument to a fixed exponent."""
    return partial(pow, exp=exponent)


# ---------- Hard ----------


def pipeline(*funcs):
    """Combine functions into one, applied from left to right."""

    def run(value):
        # Feed the result of each function into the next one.
        return reduce(lambda result, func: func(result), funcs, value)

    return run


def count_by(items, key):
    """Count items by the result of a key function."""
    counts = {}
    for item in items:
        k = key(item)
        counts[k] = counts.get(k, 0) + 1
    return counts
