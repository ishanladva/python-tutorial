"""Solutions for topic 18: Type hints.

Try the exercises yourself before you read these.
"""

from collections.abc import Iterable, Sequence
from typing import Protocol, TypedDict, runtime_checkable

# ---------- Easy ----------


def add(a: int, b: int) -> int:
    """Return a + b."""
    return a + b


def greet(name: str, times: int = 1) -> str:
    """Return "Hello, <name>!" repeated `times` times."""
    return " ".join([f"Hello, {name}!"] * times)


def find_index(items: list[str], target: str) -> int | None:
    """Return the index of target in items, or None if it is missing."""
    for index, item in enumerate(items):
        if item == target:
            return index
    return None


# ---------- Medium ----------


def word_lengths(words: Iterable[str]) -> dict[str, int]:
    """Map each word to its length."""
    return {word: len(word) for word in words}


def first[T](items: Sequence[T]) -> T | None:
    """Return the first item, or None if items is empty."""
    # T links the input and output types: first([1]) is known to be an int.
    return items[0] if items else None


class Movie(TypedDict):
    """A movie, stored as a plain dict with fixed keys."""

    title: str
    year: int


def make_movie(title: str, year: int) -> Movie:
    """Build a Movie."""
    return {"title": title, "year": year}


# ---------- Hard ----------


class Stack[T]:
    """A generic last-in, first-out stack."""

    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self._items:
            raise IndexError("empty stack")
        return self._items.pop()

    def peek(self) -> T:
        if not self._items:
            raise IndexError("empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


@runtime_checkable
class HasArea(Protocol):
    """Anything with an area() method."""

    def area(self) -> float: ...


def total_area(shapes: Iterable[HasArea]) -> float:
    """Return the sum of the areas of all shapes."""
    return float(sum(shape.area() for shape in shapes))
