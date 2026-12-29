"""Examples for topic 16: Iterators and generators.

Run this file with: python examples.py
"""

import sys
from itertools import accumulate, batched, chain, count, cycle, islice, pairwise

# ---------- iter() and next() ----------

iterator = iter([1, 2, 3])
print(next(iterator), next(iterator), next(iterator))
try:
    next(iterator)
except StopIteration:
    print("StopIteration: no more items")

# ---------- An iterator class ----------


class Countdown:
    """Count down from start to 1."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


print("Class:", list(Countdown(3)))

# ---------- A generator function ----------


def countdown(start):
    """Yield start, start - 1, ..., 1."""
    print("  (generator starts running)")
    while start > 0:
        yield start
        start -= 1


gen = countdown(3)
print("Created the generator. Nothing has run yet.")
print("First:", next(gen))
print("Rest:", list(gen))
print("Again:", list(gen))  # used up

# ---------- Memory ----------

as_list = [n * n for n in range(100_000)]
as_generator = (n * n for n in range(100_000))
print("List size:", sys.getsizeof(as_list), "bytes")
print("Generator size:", sys.getsizeof(as_generator), "bytes")
print("Same total:", sum(as_list) == sum(as_generator))

# ---------- Infinite generators ----------


def fibonacci():
    """Yield the Fibonacci numbers forever."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


print("First 10 Fibonacci numbers:", list(islice(fibonacci(), 10)))
print("First Fibonacci number above 1000:", next(n for n in fibonacci() if n > 1000))

# ---------- yield from ----------


def flatten(nested):
    """Yield all items from nested lists, at any depth."""
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


print("Flatten:", list(flatten([1, [2, [3, [4]]], 5])))

# ---------- A pipeline ----------

log_lines = [
    "INFO start",
    "",
    "ERROR disk full",
    "INFO retry",
    "   ",
    "ERROR still full",
]
non_empty = (line for line in log_lines if line.strip())
errors = (line for line in non_empty if line.startswith("ERROR"))
messages = (line.removeprefix("ERROR ") for line in errors)
print("Error messages:", list(messages))

# ---------- itertools ----------

print("count + islice:", list(islice(count(10), 3)))
print("chain:", list(chain([1, 2], (3, 4), "ab")))
print("cycle:", list(islice(cycle("ab"), 5)))
print("accumulate:", list(accumulate([1, 2, 3, 4])))
print("batched:", list(batched("abcdefg", 3)))
print("pairwise:", list(pairwise([1, 2, 3, 4])))
