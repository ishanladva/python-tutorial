"""Solutions for topic 16: Iterators and generators.

Try the exercises yourself before you read these.
"""

from itertools import islice

# ---------- Easy ----------


def countdown(n):
    """Generator: yield n, n - 1, ..., 1."""
    while n > 0:
        yield n
        n -= 1


def take(iterable, n):
    """Return the first n items of any iterable as a list."""
    # islice stops after n items, so infinite iterators are fine.
    return list(islice(iterable, n))


def fibonacci():
    """Generator: yield the Fibonacci numbers forever."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


# ---------- Medium ----------


def chunked(iterable, size):
    """Generator: yield lists of size items."""
    if size < 1:
        raise ValueError("size must be at least 1")
    chunk = []
    for item in iterable:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk:  # the last, shorter chunk
        yield chunk


def running_total(numbers):
    """Generator: yield the running total after each number."""
    total = 0
    for number in numbers:
        total += number
        yield total


class Repeat:
    """An iterator class that returns the same value a number of times."""

    def __init__(self, value, times):
        self.value = value
        self.remaining = times

    def __iter__(self):
        return self

    def __next__(self):
        if self.remaining <= 0:
            raise StopIteration
        self.remaining -= 1
        return self.value


# ---------- Hard ----------


def flatten(nested):
    """Generator: yield every item from nested lists and tuples."""
    for item in nested:
        if isinstance(item, (list, tuple)):
            # Recursion: let the inner call yield its items for us.
            yield from flatten(item)
        else:
            yield item


def unique_everseen(iterable):
    """Generator: yield items that have not been seen before, in order."""
    seen = set()
    for item in iterable:
        if item not in seen:
            seen.add(item)
            yield item
