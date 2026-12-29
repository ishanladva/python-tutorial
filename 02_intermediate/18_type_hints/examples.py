"""Examples for topic 18: Type hints.

Run this file with: python examples.py
Check it with:      mypy examples.py
"""

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from typing import Final, Literal, Protocol, Self, TypedDict, get_type_hints

# ---------- Basic annotations ----------

MAX_USERS: Final = 100


def greet(name: str, times: int = 1) -> str:
    """Return a greeting, repeated `times` times."""
    return " ".join([f"Hello, {name}!"] * times)


print(greet("Ana", 2))
print("Hints of greet:", get_type_hints(greet))

# Python does not enforce hints. This runs, but mypy would report it.
print(greet(42))  # type: ignore[arg-type]

# ---------- Collections and unions ----------


def find(users: list[str], name: str) -> int | None:
    """Return the index of name, or None."""
    for index, user in enumerate(users):
        if user == name:
            return index
    return None


users = ["Ana", "Ben"]
position = find(users, "Ben")
if position is not None:  # narrowing: position is an int below
    print("Found at", position, "->", users[position])

# ---------- Abstract collection types and callables ----------


def total(numbers: Iterable[float]) -> float:
    """Add up any iterable of numbers."""
    return sum(numbers)


print(total([1, 2.5]), total((3, 4)), total(n * n for n in range(4)))


def apply_twice(func: Callable[[int], int], value: int) -> int:
    return func(func(value))


print("apply_twice:", apply_twice(lambda n: n + 3, 1))

# ---------- Type aliases and Literal ----------

type Point = tuple[float, float]
Mode = Literal["r", "w", "a"]


def midpoint(a: Point, b: Point) -> Point:
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def describe_mode(mode: Mode) -> str:
    return {"r": "read", "w": "write", "a": "append"}[mode]


print("Midpoint:", midpoint((0, 0), (4, 2)))
print("Mode w:", describe_mode("w"))

# ---------- TypedDict ----------


class Movie(TypedDict):
    title: str
    year: int


def make_movie(title: str, year: int) -> Movie:
    return {"title": title, "year": year}


up = make_movie("Up", 2009)
print("Movie:", up, "- it is a plain", type(up).__name__)

# ---------- Generics ----------


def first[T](items: Sequence[T]) -> T | None:
    """Return the first item, or None for an empty sequence."""
    return items[0] if items else None


print("first:", first([3, 1, 2]), first("xyz"), first([]))


class Box[T]:
    """A box that holds one item of any type."""

    def __init__(self, item: T) -> None:
        self.item = item

    def get(self) -> T:
        return self.item


print("Box:", Box(42).get(), Box("hi").get())

# ---------- Protocols ----------


class HasArea(Protocol):
    def area(self) -> float: ...


@dataclass
class Square:
    side: float

    def area(self) -> float:
        return self.side**2


@dataclass
class Circle:
    radius: float

    def area(self) -> float:
        return 3.14159 * self.radius**2


def total_area(shapes: Iterable[HasArea]) -> float:
    return sum(shape.area() for shape in shapes)


print("Total area:", round(total_area([Square(2), Circle(1)]), 2))

# ---------- Self ----------


class QueryBuilder:
    def __init__(self) -> None:
        self.parts: list[str] = []

    def add(self, part: str) -> Self:
        self.parts.append(part)
        return self

    def build(self) -> str:
        return " ".join(self.parts)


print(QueryBuilder().add("SELECT *").add("FROM users").build())
