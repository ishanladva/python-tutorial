"""Exercises for topic 26: Design patterns.

Replace each "pass" with your answer, then run:
    pytest 03_advanced/26_design_patterns
"""

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Self  # noqa: F401 (you will need these)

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
    """Strategy factory: return a function that takes `percent` % off a price.

    The returned function rounds to 2 decimal places. Raise ValueError at
    once if percent is not between 0 and 100.

    Sample: percent_off(25)(80) -> 60.0
    """
    # Write your code here.
    pass


def create_shape(kind: str, **options: float) -> Circle | Square:
    """Factory: create a shape by name with a dict that maps names to classes.

    "circle" -> Circle(**options), "square" -> Square(**options).
    Raise ValueError for an unknown kind.

    Sample: create_shape("square", side=2) -> Square(side=2)
    """
    # Write your code here.
    pass


class EventBus:
    """Observer: a simple publish/subscribe event bus.

    subscribe(event, handler)    add a handler (handlers run in this order)
    unsubscribe(event, handler)  remove it; do nothing if it is not there
    publish(event, *args, **kwargs) -> int
        call every handler of the event with the arguments and return how
        many handlers were called (0 for an unknown event)
    """

    # Write your code here.
    pass


# ---------- Medium ----------


class Editor:
    """Command pattern: a text editor with undo and redo.

    .text                 the current text (starts as "")
    insert(words)         add words at the end
    delete(count) -> str  remove the last `count` characters (or fewer, if
                          the text is shorter) and return them
    undo() -> bool        reverse the last insert/delete; False if there is
                          nothing to undo
    redo() -> bool        repeat the last undone action; False if there is
                          nothing to redo
    A new insert or delete clears the redo history.
    """

    # Write your code here.
    pass


class QueryBuilder:
    """Builder: create a SQL SELECT statement with method chaining.

    Every method except build() returns self.
        select(*columns)                 default: "*"
        from_(table)                     required
        where(condition)                 may be called several times (AND)
        order_by(column, descending=False)
        limit(n)                         n must be a positive int, else ValueError
        build() -> str                   raise ValueError if no table was set

    Sample:
        QueryBuilder().select("name", "age").from_("users")
            .where("age > 18").where("active = 1")
            .order_by("age", descending=True).limit(5).build()
        -> "SELECT name, age FROM users WHERE age > 18 AND active = 1
            ORDER BY age DESC LIMIT 5" (on one line)
    """

    # Write your code here.
    pass


class ThermometerAdapter:
    """Adapter: give a LegacyThermometer a read_celsius() method.

    ThermometerAdapter(legacy).read_celsius() -> degrees Celsius, rounded
    to 1 decimal place: (fahrenheit - 32) * 5 / 9.

    Sample: ThermometerAdapter(LegacyThermometer(212)).read_celsius() -> 100.0
    """

    # Write your code here.
    pass


# ---------- Hard ----------


class Observable:
    """Observer: a value that notifies subscribers when it changes.

    Observable(value)
        .value                    read it; setting it calls every callback
                                  with (old, new), but only if new != old
        subscribe(callback) -> a function that unsubscribes this callback
                                  (calling it twice is harmless)
    """

    # Write your code here.
    pass


class Order:
    """State pattern: an order that only allows valid state changes.

    States: "pending" (start), "paid", "shipped", "delivered", "cancelled".
    Allowed moves:
        pending -> paid, pending -> cancelled
        paid    -> shipped, paid -> cancelled
        shipped -> delivered
    Methods pay(), ship(), deliver() and cancel() move to the matching
    state, or raise InvalidTransitionError. They return self.
    .state is the current state. .history is a list of all states so far,
    starting with ["pending"].
    """

    # Write your code here.
    pass
