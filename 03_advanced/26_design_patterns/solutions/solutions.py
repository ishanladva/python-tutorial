"""Solutions for topic 26: Design patterns.

Try the exercises yourself before you read these.
"""

import math
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Self

# ---------- Given classes (complete) ----------


@dataclass
class Circle:
    radius: float

    def area(self) -> float:
        return math.pi * self.radius**2


@dataclass
class Square:
    side: float

    def area(self) -> float:
        return self.side**2


class LegacyThermometer:
    """An old class with the wrong interface. Do not change it."""

    def __init__(self, fahrenheit: float) -> None:
        self._fahrenheit = fahrenheit

    def get_fahrenheit(self) -> float:
        return self._fahrenheit


class InvalidTransitionError(Exception):
    """Raised when an Order cannot move to the requested state."""


# ---------- Easy ----------


def percent_off(percent: float) -> Callable[[float], float]:
    """Strategy factory: return a function that takes percent % off a price."""
    if not 0 <= percent <= 100:
        raise ValueError(f"percent must be between 0 and 100, not {percent}")

    def apply(price: float) -> float:
        return round(price * (1 - percent / 100), 2)

    return apply


SHAPES: dict[str, Callable[..., Circle | Square]] = {"circle": Circle, "square": Square}


def create_shape(kind: str, **options: float) -> Circle | Square:
    """Factory: create a shape by name."""
    try:
        shape_class = SHAPES[kind]
    except KeyError:
        raise ValueError(f"unknown shape {kind!r}") from None
    return shape_class(**options)


class EventBus:
    """Observer: a simple publish/subscribe event bus."""

    def __init__(self) -> None:
        self._handlers: defaultdict[str, list[Callable[..., Any]]] = defaultdict(list)

    def subscribe(self, event: str, handler: Callable[..., Any]) -> None:
        self._handlers[event].append(handler)

    def unsubscribe(self, event: str, handler: Callable[..., Any]) -> None:
        if handler in self._handlers.get(event, []):
            self._handlers[event].remove(handler)

    def publish(self, event: str, *args: Any, **kwargs: Any) -> int:
        # Copy the list, so a handler may unsubscribe itself safely.
        handlers = list(self._handlers.get(event, []))
        for handler in handlers:
            handler(*args, **kwargs)
        return len(handlers)


# ---------- Medium ----------


class Editor:
    """Command pattern: a text editor with undo and redo."""

    def __init__(self) -> None:
        self.text = ""
        # Each command is a pair of functions: (do, undo).
        self._undo_stack: list[tuple[Callable[[], None], Callable[[], None]]] = []
        self._redo_stack: list[tuple[Callable[[], None], Callable[[], None]]] = []

    def _run(self, do: Callable[[], None], undo: Callable[[], None]) -> None:
        do()
        self._undo_stack.append((do, undo))
        self._redo_stack.clear()  # a new action makes old redos invalid

    def insert(self, words: str) -> None:
        def do() -> None:
            self.text += words

        def undo() -> None:
            self.text = self.text[: len(self.text) - len(words)]

        self._run(do, undo)

    def delete(self, count: int) -> str:
        removed = self.text[len(self.text) - min(count, len(self.text)) :]

        def do() -> None:
            self.text = self.text[: len(self.text) - len(removed)]

        def undo() -> None:
            self.text += removed

        self._run(do, undo)
        return removed

    def undo(self) -> bool:
        if not self._undo_stack:
            return False
        command = self._undo_stack.pop()
        command[1]()
        self._redo_stack.append(command)
        return True

    def redo(self) -> bool:
        if not self._redo_stack:
            return False
        command = self._redo_stack.pop()
        command[0]()
        self._undo_stack.append(command)
        return True


class QueryBuilder:
    """Builder: create a SQL SELECT statement with method chaining."""

    def __init__(self) -> None:
        self._columns: tuple[str, ...] = ("*",)
        self._table: str | None = None
        self._conditions: list[str] = []
        self._order: str | None = None
        self._limit: int | None = None

    def select(self, *columns: str) -> Self:
        self._columns = columns or ("*",)
        return self

    def from_(self, table: str) -> Self:
        self._table = table
        return self

    def where(self, condition: str) -> Self:
        self._conditions.append(condition)
        return self

    def order_by(self, column: str, descending: bool = False) -> Self:
        self._order = f"{column} DESC" if descending else column
        return self

    def limit(self, n: int) -> Self:
        if isinstance(n, bool) or not isinstance(n, int) or n <= 0:
            raise ValueError(f"limit must be a positive whole number, not {n!r}")
        self._limit = n
        return self

    def build(self) -> str:
        if not self._table:
            raise ValueError("call from_() before build()")
        parts = [f"SELECT {', '.join(self._columns)}", f"FROM {self._table}"]
        if self._conditions:
            parts.append("WHERE " + " AND ".join(self._conditions))
        if self._order:
            parts.append(f"ORDER BY {self._order}")
        if self._limit is not None:
            parts.append(f"LIMIT {self._limit}")
        return " ".join(parts)


class ThermometerAdapter:
    """Adapter: give a LegacyThermometer a read_celsius() method."""

    def __init__(self, legacy: LegacyThermometer) -> None:
        self._legacy = legacy

    def read_celsius(self) -> float:
        return round((self._legacy.get_fahrenheit() - 32) * 5 / 9, 1)


# ---------- Hard ----------


class Observable:
    """Observer: a value that notifies subscribers when it changes."""

    def __init__(self, value: Any) -> None:
        self._value = value
        self._callbacks: list[Callable[[Any, Any], None]] = []

    @property
    def value(self) -> Any:
        return self._value

    @value.setter
    def value(self, new: Any) -> None:
        old = self._value
        if new == old:
            return
        self._value = new
        for callback in list(self._callbacks):
            callback(old, new)

    def subscribe(self, callback: Callable[[Any, Any], None]) -> Callable[[], None]:
        self._callbacks.append(callback)

        def unsubscribe() -> None:
            if callback in self._callbacks:
                self._callbacks.remove(callback)

        return unsubscribe


TRANSITIONS: dict[str, set[str]] = {
    "pending": {"paid", "cancelled"},
    "paid": {"shipped", "cancelled"},
    "shipped": {"delivered"},
    "delivered": set(),
    "cancelled": set(),
}


class Order:
    """State pattern: an order that only allows valid state changes."""

    def __init__(self) -> None:
        self.history = ["pending"]

    @property
    def state(self) -> str:
        return self.history[-1]

    def _move(self, target: str) -> Self:
        if target not in TRANSITIONS[self.state]:
            raise InvalidTransitionError(f"cannot go from {self.state} to {target}")
        self.history.append(target)
        return self

    def pay(self) -> Self:
        return self._move("paid")

    def ship(self) -> Self:
        return self._move("shipped")

    def deliver(self) -> Self:
        return self._move("delivered")

    def cancel(self) -> Self:
        return self._move("cancelled")
