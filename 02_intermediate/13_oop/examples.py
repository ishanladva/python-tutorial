"""Examples for topic 13: Object-oriented programming.

Run this file with: python examples.py
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field

# ---------- A simple class ----------


class Dog:
    """A dog with a name and an age."""

    species = "Canis familiaris"  # class attribute, shared by all dogs

    def __init__(self, name, age):
        self.name = name  # instance attributes
        self.age = age

    def bark(self):
        """Return the sound this dog makes."""
        return f"{self.name} says Woof!"

    def __repr__(self):
        return f"Dog({self.name!r}, {self.age})"

    def __str__(self):
        return f"{self.name}, {self.age} years old"


rex = Dog("Rex", 3)
fido = Dog("Fido", 5)
print(rex.bark())
print(str(rex))  # uses __str__
print([rex, fido])  # lists use __repr__
print(rex.species, fido.species)

# ---------- Properties ----------


class Temperature:
    """A temperature that cannot go below absolute zero."""

    def __init__(self, celsius):
        self.celsius = celsius  # uses the setter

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


t = Temperature(25)
print("25 C =", t.fahrenheit, "F")
t.celsius = 100
print("100 C =", t.fahrenheit, "F")
try:
    t.celsius = -300
except ValueError as error:
    print("Error:", error)

# ---------- Class methods and static methods ----------


class Date:
    """A calendar date."""

    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, text):
        """Create a Date from text such as "2026-12-29"."""
        year, month, day = text.split("-")
        return cls(int(year), int(month), int(day))

    @staticmethod
    def is_leap(year):
        """Return True for leap years."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def __repr__(self):
        return f"Date({self.year}, {self.month}, {self.day})"


print(Date.from_string("2026-12-29"))
print("2028 is a leap year:", Date.is_leap(2028))

# ---------- Inheritance ----------


class Animal:
    """Base class for animals."""

    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def describe(self):
        return f"{self.name} says {self.speak()}"


class Cat(Animal):
    def speak(self):
        return "Meow"


class Puppy(Animal):
    def __init__(self, name, toy):
        super().__init__(name)
        self.toy = toy

    def speak(self):
        return "Yip"

    def describe(self):
        return super().describe() + f" and loves its {self.toy}"


for animal in [Animal("Thing"), Cat("Tom"), Puppy("Bolt", "ball")]:
    print(animal.describe())
print("Is Tom an Animal?", isinstance(Cat("Tom"), Animal))

# ---------- Abstract base classes ----------


class Shape(ABC):
    """Every shape must know its area."""

    @abstractmethod
    def area(self):
        """Return the area."""

    def describe(self):
        return f"{type(self).__name__} with area {self.area():.2f}"


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side**2


print(Square(3).describe())
try:
    Shape()
except TypeError as error:
    print("Error:", error)

# ---------- Composition ----------


class Engine:
    def start(self):
        return "Vroom"


class Car:
    def __init__(self, model):
        self.model = model
        self.engine = Engine()  # a Car HAS an Engine

    def start(self):
        return f"{self.model}: {self.engine.start()}"


print(Car("Mini").start())

# ---------- Dataclasses ----------


@dataclass
class Product:
    name: str
    price: float
    tags: list = field(default_factory=list)


pen = Product("Pen", 1.5)
pen.tags.append("office")
print(pen)
print("Equal?", Product("Pen", 1.5) == Product("Pen", 1.5))


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int


print("Sorted:", sorted([Version(1, 10), Version(1, 2), Version(0, 9)]))
try:
    Version(1, 0).major = 2
except AttributeError as error:
    print("Frozen:", type(error).__name__)
