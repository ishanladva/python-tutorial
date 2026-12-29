"""Exercises for topic 18: Type hints.

Write the code AND add the type hints that each docstring asks for. The
tests check your hints with typing.get_type_hints(). Then run:
    pytest 02_intermediate/18_type_hints
    mypy 02_intermediate/18_type_hints/exercises.py
"""

from collections.abc import Iterable, Sequence  # noqa: F401 (you will need these)
from typing import Protocol, TypedDict, runtime_checkable  # noqa: F401

# ---------- Easy ----------


def add(a, b):
    """Return a + b.

    Hints: a: int, b: int, returns int.
    Sample: add(2, 3) -> 5
    """
    # Write your code here.
    pass


def greet(name, times=1):
    """Return "Hello, <name>!" repeated `times` times, separated by spaces.

    Hints: name: str, times: int (default 1), returns str.
    Sample: greet("Ana", 2) -> "Hello, Ana! Hello, Ana!"
    """
    # Write your code here.
    pass


def find_index(items, target):
    """Return the index of target in items, or None if it is missing.

    Hints: items: list[str], target: str, returns int | None.
    Sample: find_index(["a", "b"], "b") -> 1
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def word_lengths(words):
    """Map each word to its length.

    Hints: words: Iterable[str] (from collections.abc), returns dict[str, int].
    Sample: word_lengths(("hi", "cat")) -> {"hi": 2, "cat": 3}
    """
    # Write your code here.
    pass


def first(items):
    """Return the first item, or None if items is empty.

    Make it generic with a type parameter T (Python 3.12 syntax):
        def first[T](items: Sequence[T]) -> T | None
    Sample: first([3, 1]) -> 3, first("") -> None
    """
    # Write your code here.
    pass


class Movie:
    """Make this a TypedDict with two keys: title: str and year: int."""

    # Write your code here.
    pass


def make_movie(title, year):
    """Build a Movie.

    Hints: title: str, year: int, returns Movie.
    Sample: make_movie("Up", 2009) -> {"title": "Up", "year": 2009}
    """
    # Write your code here.
    pass


# ---------- Hard ----------


class Stack:
    """A generic last-in, first-out stack: class Stack[T].

    Methods (all with hints):
        push(item: T) -> None
        pop() -> T       remove and return the top item
        peek() -> T      return the top item without removing it
        is_empty() -> bool
        __len__() -> int
    pop() and peek() raise IndexError("empty stack") on an empty stack.

    Sample:
        stack = Stack[int](); stack.push(1); stack.push(2); stack.pop() -> 2
    """

    # Write your code here.
    pass


class HasArea:
    """A runtime-checkable Protocol for objects with an area() -> float method.

    Use @runtime_checkable and inherit from Protocol. Any class with an
    area() method must pass isinstance(obj, HasArea), without inheriting.
    """

    # Write your code here.
    pass


def total_area(shapes):
    """Return the sum of the areas of all shapes.

    Hints: shapes: Iterable[HasArea], returns float.
    Sample: total_area([Square(2), Square(3)]) -> 13.0
    """
    # Write your code here.
    pass
