"""Solutions for topic 23: Internals.

Try the exercises yourself before you read these.
"""

import copy
import math
import weakref
from collections.abc import Iterable, Iterator
from functools import total_ordering
from typing import Any, overload

# ---------- Easy ----------


def same_object(a: object, b: object) -> bool:
    """Return True if a and b are the very same object."""
    return a is b


def is_hashable(value: object) -> bool:
    """Return True if value can be used as a dict key."""
    try:
        hash(value)
    except TypeError:
        return False
    return True


def independent_copy(data: Any) -> Any:
    """Return a copy that shares no mutable parts with the original."""
    return copy.deepcopy(data)


# ---------- Medium ----------


class Vector2D:
    """An immutable 2D vector."""

    __slots__ = ("x", "y")

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Vector2D({self.x}, {self.y})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self) -> int:
        # Based on the same fields as __eq__, so equal vectors hash equally.
        return hash((self.x, self.y))

    def __add__(self, other: object) -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other: object) -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, factor: object) -> "Vector2D":
        if not isinstance(factor, int | float) or isinstance(factor, bool):
            return NotImplemented
        return Vector2D(self.x * factor, self.y * factor)

    __rmul__ = __mul__  # 3 * v: int.__mul__ fails, so Python tries this

    def __abs__(self) -> float:
        return math.hypot(self.x, self.y)

    def __bool__(self) -> bool:
        return bool(self.x or self.y)

    def __iter__(self) -> Iterator[float]:
        yield self.x
        yield self.y


class Playlist:
    """A sequence of song titles."""

    def __init__(self, songs: Iterable[str]) -> None:
        self._songs = list(songs)

    def __len__(self) -> int:
        return len(self._songs)

    @overload
    def __getitem__(self, index: int) -> str: ...
    @overload
    def __getitem__(self, index: slice) -> "Playlist": ...
    def __getitem__(self, index: int | slice) -> "str | Playlist":
        if isinstance(index, slice):
            return Playlist(self._songs[index])
        return self._songs[index]

    def __contains__(self, song: object) -> bool:
        return song in self._songs

    def __iter__(self) -> Iterator[str]:
        return iter(self._songs)

    def __repr__(self) -> str:
        return f"Playlist({self._songs!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Playlist):
            return NotImplemented
        return self._songs == other._songs

    __hash__ = None  # type: ignore[assignment]  # mutable contents: not hashable


@total_ordering
class Version:
    """A version number that compares correctly."""

    def __init__(self, text: str) -> None:
        parts = text.split(".")
        if not all(part.isdigit() for part in parts):
            raise ValueError(f"Invalid version: {text!r}")
        self.text = text
        self.parts = tuple(int(part) for part in parts)

    def _key(self) -> tuple[int, ...]:
        # Drop trailing zeros, so 1.2 and 1.2.0 have the same key (and hash).
        parts = list(self.parts)
        while len(parts) > 1 and parts[-1] == 0:
            parts.pop()
        return tuple(parts)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return self._key() == other._key()

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return self._key() < other._key()

    def __hash__(self) -> int:
        return hash(self._key())

    def __str__(self) -> str:
        return self.text

    def __repr__(self) -> str:
        return f"Version({self.text!r})"


# ---------- Hard ----------


class Matrix:
    """A small matrix of numbers."""

    def __init__(self, rows: list[list[float]]) -> None:
        if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
            raise ValueError("rows must be non-empty and of equal length")
        self.rows = [
            list(row) for row in rows
        ]  # copy, so outside changes cannot leak in

    @property
    def shape(self) -> tuple[int, int]:
        return len(self.rows), len(self.rows[0])

    def __getitem__(self, key: tuple[int, int]) -> float:
        row, column = key
        return self.rows[row][column]

    def __matmul__(self, other: object) -> "Matrix":
        if not isinstance(other, Matrix):
            return NotImplemented
        n, m = self.shape
        m2, p = other.shape
        if m != m2:
            raise ValueError(f"cannot multiply {self.shape} by {other.shape}")
        return Matrix(
            [
                [sum(self[i, k] * other[k, j] for k in range(m)) for j in range(p)]
                for i in range(n)
            ]
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Matrix):
            return NotImplemented
        return self.rows == other.rows

    __hash__ = None  # type: ignore[assignment]

    def __repr__(self) -> str:
        return f"Matrix({self.rows!r})"


class Registry:
    """Remember objects by name without keeping them alive."""

    def __init__(self) -> None:
        self._objects: weakref.WeakValueDictionary[str, Any] = (
            weakref.WeakValueDictionary()
        )

    def register(self, name: str, obj: Any) -> None:
        self._objects[name] = obj

    def get(self, name: str) -> Any:
        return self._objects.get(name)

    def names(self) -> list[str]:
        return sorted(self._objects.keys())

    def __len__(self) -> int:
        return len(self._objects)
