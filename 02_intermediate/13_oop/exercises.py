"""Exercises for topic 13: Object-oriented programming.

Replace each "pass" with your answer, then run:
    pytest 02_intermediate/13_oop

Some exercises ask you to write a whole class. Read each docstring.
"""

from abc import ABC, abstractmethod  # noqa: F401 (you will need these)
from dataclasses import dataclass  # noqa: F401 (you will need this)

# ---------- Easy ----------


class Rectangle:
    """A rectangle with a width and a height.

    Methods:
        area() -> width * height
        perimeter() -> 2 * (width + height)

    Sample: Rectangle(3, 4).area() -> 12
    """

    def __init__(self, width, height):
        # Write your code here.
        pass

    def area(self):
        # Write your code here.
        pass

    def perimeter(self):
        # Write your code here.
        pass


class BankAccount:
    """A bank account.

    BankAccount(owner, balance=0)
        .owner    the owner's name
        .balance  a read-only property (use a _balance attribute inside)
        deposit(amount)  -> adds amount and returns the new balance
        withdraw(amount) -> subtracts amount and returns the new balance
        repr(account)    -> "BankAccount('Ana', 100)"

    Both methods raise ValueError if amount is 0 or less. withdraw() also
    raises ValueError if amount is more than the balance.

    Sample: BankAccount("Ana", 100).deposit(50) -> 150
    """

    # Write your code here.
    pass


class Temperature:
    """A temperature in degrees Celsius.

    Temperature(celsius)
        .celsius     a property. Setting a value below -273.15 raises
                     ValueError (also in __init__).
        .fahrenheit  a property: celsius * 9 / 5 + 32. Setting it changes
                     celsius: celsius = (fahrenheit - 32) * 5 / 9.

    Sample: Temperature(100).fahrenheit -> 212.0
    """

    # Write your code here.
    pass


# ---------- Medium ----------


class Animal:
    """Base class for animals.

    Animal(name)
        .name
        speak()    -> raise NotImplementedError (subclasses override it)
        describe() -> "<name> says <speak()>"
    """

    # Write your code here.
    pass


class Dog(Animal):
    """A dog. speak() returns "Woof".

    Sample: Dog("Rex").describe() -> "Rex says Woof"
    """

    # Write your code here.
    pass


class Cat(Animal):
    """A cat. speak() returns "Meow"."""

    # Write your code here.
    pass


class Point:
    """A frozen dataclass with two fields, x and y.

    Replace this class with a dataclass:
        @dataclass(frozen=True)
        x: float
        y: float
        distance_to(other) -> the straight-line distance to another Point
        origin()           -> a classmethod that returns Point(0, 0)

    Sample: Point(0, 0).distance_to(Point(3, 4)) -> 5.0
    """

    # Write your code here.
    pass


class Inventory:
    """Track how many of each item a shop has.

    Inventory()
        add(name, quantity=1)    -> raise ValueError if quantity <= 0
        remove(name, quantity=1) -> raise KeyError if the item is missing,
                                    ValueError if quantity <= 0 or there
                                    are not enough. Remove the item
                                    completely when it reaches 0.
        count(name)              -> the quantity, or 0 if missing
        total_items()            -> the sum of all quantities
        len(inventory)           -> the number of different items

    Sample:
        inv = Inventory(); inv.add("apple", 3); inv.count("apple") -> 3
    """

    # Write your code here.
    pass


# ---------- Hard ----------


class Shape:
    """An abstract base class for shapes. Make it inherit from ABC.

    area()     -> an abstract method
    describe() -> "<ClassName> with area <area to 2 decimals>"

    Shape() must raise TypeError, because it is abstract.
    """

    # Write your code here.
    pass


class Circle(Shape):
    """Circle(radius). area() -> math.pi * radius ** 2.

    Sample: Circle(1).describe() -> "Circle with area 3.14"
    """

    # Write your code here.
    pass


class Square(Shape):
    """Square(side). area() -> side ** 2."""

    # Write your code here.
    pass


def total_area(shapes):
    """Return the sum of the areas of a list of shapes.

    Sample: total_area([Square(2), Square(3)]) -> 13
    """
    # Write your code here.
    pass


class Money:
    """An amount of money, stored in whole cents. Make it a frozen dataclass.

    Money(cents, currency)
        str(money)             -> "12.50 EUR" (always 2 decimals)
        money + other          -> a new Money. Raise ValueError if the
                                  currencies differ.
        Money.from_string(txt) -> a classmethod: "12.50 EUR" -> Money(1250,
                                  "EUR"), "3 USD" -> Money(300, "USD").
                                  Raise ValueError for more than 2 decimals
                                  or bad text.
    Equal amounts in the same currency are equal (==).

    Sample: str(Money(1250, "EUR") + Money(5, "EUR")) -> "12.55 EUR"
    """

    # Write your code here.
    pass
