"""Examples for topic 15: Functional tools.

Run this file with: python examples.py
"""

import operator
from functools import partial, reduce
from operator import itemgetter

# ---------- lambda ----------

print((lambda a, b: a + b)(2, 3))  # 5

# ---------- sorted, min and max with key ----------

words = ["banana", "kiwi", "apple", "fig"]
print("By length:", sorted(words, key=len))
print("Longest:", max(words, key=len))
print("By last letter:", sorted(words, key=lambda word: word[-1]))

people = [
    {"name": "Cleo", "age": 30},
    {"name": "Ana", "age": 30},
    {"name": "Ben", "age": 25},
]
print("Youngest:", min(people, key=lambda person: person["age"])["name"])
by_age_then_name = sorted(people, key=lambda person: (person["age"], person["name"]))
print("By age, then name:", [person["name"] for person in by_age_then_name])
print(
    "Oldest first:",
    [p["name"] for p in sorted(people, key=itemgetter("age"), reverse=True)],
)

# ---------- map and filter ----------

numbers = [3, -1, 4, -1, 5, -9]
print("abs:", list(map(abs, numbers)))
print("positive:", list(filter(lambda n: n > 0, numbers)))
print("as ints:", list(map(int, ["1", "2", "3"])))

lazy = map(abs, numbers)
print("A map object:", lazy)
print("First pass:", list(lazy))
print("Second pass:", list(lazy))  # empty: an iterator is used up after one pass

# ---------- reduce ----------

print("Product:", reduce(lambda total, n: total * n, [1, 2, 3, 4], 1))
print("Product of nothing:", reduce(operator.mul, [], 1))
print("Longest with reduce:", reduce(lambda a, b: a if len(a) >= len(b) else b, words))

# ---------- partial ----------


def power(base, exponent):
    """Return base to the power of exponent."""
    return base**exponent


square = partial(power, exponent=2)
cube = partial(power, exponent=3)
print("square(5) =", square(5), "cube(2) =", cube(2))

parse_binary = partial(int, base=2)
print("int('1011', base=2) =", parse_binary("1011"))

# ---------- any and all ----------

print("Any above 4?", any(n > 4 for n in numbers))
print("All above -10?", all(n > -10 for n in numbers))
print("any([]) =", any([]), " all([]) =", all([]))

# ---------- Building a pipeline from small pure functions ----------


def strip_all(texts):
    return [text.strip() for text in texts]


def drop_empty(texts):
    return [text for text in texts if text]


def lowercase(texts):
    return [text.lower() for text in texts]


raw = ["  Apple ", "", "BANANA", "  ", "Cherry"]
steps = [strip_all, drop_empty, lowercase]
print("Cleaned:", reduce(lambda data, step: step(data), steps, raw))
