"""Exercises for topic 23: Internals.

Replace each "pass" with your answer, then run:
    pytest 03_advanced/23_internals
"""

import copy  # noqa: F401 (you will need it below)
import weakref  # noqa: F401 (you will need it below)
from functools import total_ordering  # noqa: F401 (you will need it below)
from typing import Any

# ---------- Easy ----------


def same_object(a: object, b: object) -> bool:
    """Return True if a and b are the very same object (not just equal).

    Sample: x = [1]; same_object(x, x) -> True; same_object([1], [1]) -> False
    """
    # Write your code here.
    pass


def is_hashable(value: object) -> bool:
    """Return True if value can be used as a dict key.

    Hint: try hash(value).

    Sample: is_hashable((1, 2)) -> True, is_hashable([1, 2]) -> False
    """
    # Write your code here.
    pass


def independent_copy(data: Any) -> Any:
    """Return a copy of data that shares no mutable parts with the original.

    Sample: changing independent_copy(nested)[0][0] never changes nested.
    """
    # Write your code here.
    pass


# ---------- Medium ----------


class Vector2D:
    """An immutable 2D vector.

    Vector2D(x, y)
        __slots__ = ("x", "y")      no __dict__
        repr(v)                     "Vector2D(1, 2)"
        v == w, hash(v)             equal vectors have equal hashes
        v + w, v - w                new vectors
        v * 3 and 3 * v             scale by a number
        abs(v)                      the length, math.hypot(x, y)
        bool(v)                     False only for Vector2D(0, 0)
        x, y = v                    unpacking (implement __iter__)
    Return NotImplemented for unsupported operand types.
    """

    # Write your code here.
    pass


class Playlist:
    """A sequence of song titles.

    Playlist(songs)          songs is any iterable of strings
        len(p)
        p[0], p[-1]          a single title
        p[1:3]               a NEW Playlist
        "song" in p
        for song in p
        repr(p)              "Playlist(['a', 'b'])"
        p1 == p2             equal if the songs are equal and in order
    """

    # Write your code here.
    pass


class Version:
    """A version number such as "1.10.2" that compares correctly.

    Version("1.10.2")
        Compare by numbers: Version("1.10") > Version("1.9").
        Missing parts count as 0: Version("1.2") == Version("1.2.0").
        Support ==, !=, <, <=, >, >= (use functools.total_ordering),
        hash() consistent with ==, str(v) -> "1.10.2",
        repr(v) -> "Version('1.10.2')".
        Raise ValueError for text that is not numbers separated by dots.
    """

    # Write your code here.
    pass


# ---------- Hard ----------


class Matrix:
    """A small matrix of numbers.

    Matrix(rows)                a list of equal-length rows; raise
                                ValueError if rows are empty or ragged
        m.shape                 (number of rows, number of columns)
        m[r, c]                 one value (the key is a tuple)
        m @ other               matrix multiplication; raise ValueError
                                if the shapes do not fit
        m == other              equal shapes and values
        repr(m)                 "Matrix([[1, 2], [3, 4]])"

    Sample: Matrix([[1, 2], [3, 4]]) @ Matrix([[5], [6]]) == Matrix([[17], [39]])
    """

    # Write your code here.
    pass


class Registry:
    """Remember objects by name WITHOUT keeping them alive.

    Use weakref.WeakValueDictionary.
        register(name, obj) -> None
        get(name)           -> the object, or None if it is gone or unknown
        names()             -> a sorted list of names whose objects are alive
        len(registry)       -> how many objects are alive

    Sample:
        registry.register("s", session); del session; gc.collect()
        registry.get("s") -> None
    """

    # Write your code here.
    pass
