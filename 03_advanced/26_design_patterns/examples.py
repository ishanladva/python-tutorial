"""Examples for topic 26: Design patterns.

Run this file with: python examples.py
"""

import math
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol, Self

# ---------- Strategy ----------

type Discount = Callable[[float], float]


def no_discount(price: float) -> float:
    return price


def percent_off(percent: float) -> Discount:
    def apply(price: float) -> float:
        return round(price * (1 - percent / 100), 2)

    return apply


def checkout(prices: list[float], discount: Discount = no_discount) -> float:
    return round(sum(discount(price) for price in prices), 2)


print("Strategy:", checkout([10, 20]), checkout([10, 20], percent_off(10)))

# ---------- Factory ----------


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


SHAPES: dict[str, Callable[..., Circle | Square]] = {"circle": Circle, "square": Square}


def create_shape(kind: str, **options: float) -> Circle | Square:
    try:
        return SHAPES[kind](**options)
    except KeyError:
        raise ValueError(f"unknown shape {kind!r}") from None


config = [{"kind": "circle", "radius": 1.0}, {"kind": "square", "side": 2.0}]
for entry in config:
    options = {key: value for key, value in entry.items() if key != "kind"}
    shape = create_shape(str(entry["kind"]), **options)  # type: ignore[arg-type]
    print("Factory:", shape, round(shape.area(), 2))

# ---------- Observer ----------


class EventBus:
    def __init__(self) -> None:
        self._handlers: defaultdict[str, list[Callable[..., None]]] = defaultdict(list)

    def subscribe(self, event: str, handler: Callable[..., None]) -> None:
        self._handlers[event].append(handler)

    def publish(self, event: str, *args: object) -> None:
        for handler in self._handlers[event]:
            handler(*args)


bus = EventBus()
bus.subscribe("order_paid", lambda order_id: print("  send receipt for", order_id))
bus.subscribe("order_paid", lambda order_id: print("  update stock for", order_id))
print("Observer:")
bus.publish("order_paid", 42)

# ---------- Adapter ----------


class LegacyThermometer:
    def get_fahrenheit(self) -> float:
        return 98.6


class CelsiusSensor(Protocol):
    def read_celsius(self) -> float: ...


class ThermometerAdapter:
    def __init__(self, legacy: LegacyThermometer) -> None:
        self._legacy = legacy

    def read_celsius(self) -> float:
        return round((self._legacy.get_fahrenheit() - 32) * 5 / 9, 1)


def report(sensor: CelsiusSensor) -> str:
    return f"{sensor.read_celsius()} C"


print("Adapter:", report(ThermometerAdapter(LegacyThermometer())))

# ---------- Command with undo ----------


class Editor:
    def __init__(self) -> None:
        self.text = ""
        self._undo: list[Callable[[], None]] = []

    def insert(self, words: str) -> None:
        self.text += words
        self._undo.append(lambda: self._remove(len(words)))

    def _remove(self, count: int) -> None:
        self.text = self.text[:-count]

    def undo(self) -> None:
        if self._undo:
            self._undo.pop()()


editor = Editor()
editor.insert("Hello")
editor.insert(", world")
print("Command:", repr(editor.text), end=" -> ")
editor.undo()
print(repr(editor.text))

# ---------- Builder with method chaining ----------


class QueryBuilder:
    def __init__(self) -> None:
        self._columns: tuple[str, ...] = ("*",)
        self._table = ""
        self._conditions: list[str] = []

    def select(self, *columns: str) -> Self:
        self._columns = columns
        return self

    def from_(self, table: str) -> Self:
        self._table = table
        return self

    def where(self, condition: str) -> Self:
        self._conditions.append(condition)
        return self

    def build(self) -> str:
        sql = f"SELECT {', '.join(self._columns)} FROM {self._table}"
        if self._conditions:
            sql += " WHERE " + " AND ".join(self._conditions)
        return sql


print(
    "Builder:", QueryBuilder().select("name").from_("users").where("age > 18").build()
)

# ---------- State machine ----------

TRANSITIONS = {
    "pending": {"paid", "cancelled"},
    "paid": {"shipped", "cancelled"},
    "shipped": {"delivered"},
}


def move(current: str, target: str) -> str:
    if target not in TRANSITIONS.get(current, set()):
        raise ValueError(f"cannot go from {current} to {target}")
    return target


state = "pending"
for target in ["paid", "shipped", "cancelled"]:
    try:
        state = move(state, target)
        print("State:", state)
    except ValueError as error:
        print("State:", error)

# ---------- Dependency injection ----------


class FakeMailer:
    def __init__(self) -> None:
        self.sent: list[str] = []

    def send(self, to: str, message: str) -> None:
        self.sent.append(f"{to}: {message}")


class SignupService:
    def __init__(self, mailer: FakeMailer) -> None:
        self.mailer = mailer  # injected, so tests can pass a fake

    def sign_up(self, email: str) -> None:
        self.mailer.send(email, "Welcome!")


mailer = FakeMailer()
SignupService(mailer).sign_up("ana@example.com")
print("Dependency injection:", mailer.sent)
