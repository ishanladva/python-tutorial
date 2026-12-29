"""Solutions for topic 13: Object-oriented programming.

Try the exercises yourself before you read these.
"""

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass

# ---------- Easy ----------


class Rectangle:
    """A rectangle with a width and a height."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class BankAccount:
    """A bank account."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance  # "_" means: change it through methods only

    @property
    def balance(self):
        # No setter, so account.balance = 5 raises AttributeError.
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self._balance:
            raise ValueError("Not enough money")
        self._balance -= amount
        return self._balance

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self._balance})"


class Temperature:
    """A temperature in degrees Celsius."""

    def __init__(self, celsius):
        self.celsius = celsius  # goes through the setter, so it is checked

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        # Reuse the celsius setter, so the check happens in one place.
        self.celsius = (value - 32) * 5 / 9


# ---------- Medium ----------


class Animal:
    """Base class for animals."""

    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclasses must implement speak()")

    def describe(self):
        return f"{self.name} says {self.speak()}"


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


@dataclass(frozen=True)
class Point:
    """A point in 2D space."""

    x: float
    y: float

    def distance_to(self, other):
        return math.hypot(other.x - self.x, other.y - self.y)

    @classmethod
    def origin(cls):
        return cls(0, 0)


class Inventory:
    """Track how many of each item a shop has."""

    def __init__(self):
        # Composition: the inventory HAS a dictionary.
        self._items = {}

    def add(self, name, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        self._items[name] = self._items.get(name, 0) + quantity

    def remove(self, name, quantity=1):
        if name not in self._items:
            raise KeyError(name)
        if quantity <= 0 or quantity > self._items[name]:
            raise ValueError(f"Cannot remove {quantity} {name}")
        self._items[name] -= quantity
        if self._items[name] == 0:
            del self._items[name]

    def count(self, name):
        return self._items.get(name, 0)

    def total_items(self):
        return sum(self._items.values())

    def __len__(self):
        return len(self._items)


# ---------- Hard ----------


class Shape(ABC):
    """An abstract base class for shapes."""

    @abstractmethod
    def area(self):
        """Return the area."""

    def describe(self):
        # type(self).__name__ is the name of the real subclass.
        return f"{type(self).__name__} with area {self.area():.2f}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side**2


def total_area(shapes):
    """Return the sum of the areas of a list of shapes."""
    total = 0
    for shape in shapes:
        total += shape.area()
    return total


@dataclass(frozen=True)
class Money:
    """An amount of money, stored in whole cents."""

    cents: int
    currency: str

    def __str__(self):
        return f"{self.cents // 100}.{self.cents % 100:02d} {self.currency}"

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented  # let Python raise a TypeError
        if other.currency != self.currency:
            raise ValueError("Cannot add different currencies")
        return Money(self.cents + other.cents, self.currency)

    @classmethod
    def from_string(cls, text):
        parts = text.split()
        if len(parts) != 2:
            raise ValueError(f"Expected '<amount> <currency>', got {text!r}")
        amount, currency = parts
        whole, _, fraction = amount.partition(".")
        if not whole.isdigit() or len(fraction) > 2:
            raise ValueError(f"Invalid amount: {amount!r}")
        if fraction and not fraction.isdigit():
            raise ValueError(f"Invalid amount: {amount!r}")
        # "5" means 50 cents, "05" means 5 cents, "" means 0 cents.
        if len(fraction) == 1:
            fraction += "0"
        cents = int(fraction) if fraction else 0
        return cls(int(whole) * 100 + cents, currency)
