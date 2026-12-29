# 13 Object-Oriented Programming (OOP)

## What it is

**Object-oriented programming** groups data and the functions that work on
that data into one unit, called an **object**.

- A **class** is a blueprint, such as "bank account".
- An **object** (or **instance**) is one thing made from the class, such as
  "Ana's account".
- An **attribute** is a piece of data stored on an object, such as
  `balance`.
- A **method** is a function defined in a class, such as `deposit()`.

You have used objects all along: `"hi".upper()` calls the `upper` method of
a `str` object.

## Why it matters

Classes help you model real things in code. They keep related data and
behaviour together, hide details behind simple methods and make large
programs easier to organise and extend.

## Defining a class

```python
class Dog:
    """A dog with a name."""

    def __init__(self, name, age):
        self.name = name    # attributes
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"


rex = Dog("Rex", 3)     # create an instance
print(rex.name)         # Rex
print(rex.bark())       # Rex says Woof!
```

- Class names use **CamelCase**: `BankAccount`, not `bank_account`.
- `__init__` is the **initialiser**. Python calls it when you create an
  object.
- `self` is the object itself. Python passes it in automatically, so you
  call `rex.bark()`, not `rex.bark(rex)`.

## Class attributes

An attribute defined in the class body is shared by all instances:

```python
class Dog:
    species = "Canis familiaris"   # class attribute, shared

    def __init__(self, name):
        self.name = name           # instance attribute, one per object
```

## `__str__` and `__repr__`

These **special methods** (also called **dunder methods**, for "double
underscore") control how an object looks as text:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"   # for developers

    def __str__(self):
        return f"({self.x}, {self.y})"        # for users
```

`print(p)` uses `__str__`. The REPL and lists use `__repr__`. A good
`__repr__` looks like the code that creates the object.

Inside an f-string, `!r` uses `repr()` instead of `str()`. For strings, this
adds quotes: `f"Dog({name!r})"` gives `Dog('Rex')`.

## Encapsulation and properties

**Encapsulation** means hiding internal details. Python has no truly private
attributes. By convention, a name that starts with `_` is internal: "do not
touch from outside".

A **property** looks like an attribute but runs a method. Use it to compute
a value or to check new values:

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius        # goes through the setter below

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):             # read-only, computed
        return self._celsius * 9 / 5 + 32
```

`@property` is a **decorator**: a line starting with `@` that changes the
function below it. You will write your own decorators in topic 17.

## Class methods and static methods

- A **class method** gets the class (`cls`) instead of an instance. It is
  often used as an alternative constructor.
- A **static method** gets neither. It is a plain function that lives in the
  class.

```python
class Date:
    def __init__(self, year, month, day):
        self.year, self.month, self.day = year, month, day

    @classmethod
    def from_string(cls, text):        # Date.from_string("2026-12-29")
        year, month, day = text.split("-")
        return cls(int(year), int(month), int(day))

    @staticmethod
    def is_leap(year):
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

## Inheritance

**Inheritance** creates a new class (the **subclass** or **child**) from an
existing class (the **base class** or **parent**). The child gets all the
parent's methods and can add or change (**override**) them.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def describe(self):
        return f"{self.name} says {self.speak()}"


class Cat(Animal):
    def speak(self):                 # override
        return "Meow"


class Puppy(Animal):
    def __init__(self, name, toy):
        super().__init__(name)       # run the parent's __init__
        self.toy = toy

    def speak(self):
        return "Yip"


print(Cat("Tom").describe())         # Tom says Meow
```

`super()` gives access to the parent class. `isinstance(obj, Animal)` is
`True` for instances of `Animal` and all its subclasses.

## Abstract base classes

An **abstract base class** defines methods that every subclass must have.
You cannot create an instance of it directly.

```python
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        """Return the area."""


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side**2


# Shape()   # TypeError: can't instantiate abstract class
print(Square(3).area())  # 9
```

## Composition

**Composition** means building an object out of other objects: a `Car`
**has an** `Engine`. Inheritance means "**is a**": a `Cat` is an `Animal`.

```python
class Engine:
    def start(self):
        return "Vroom"


class Car:
    def __init__(self):
        self.engine = Engine()    # a Car has an Engine

    def start(self):
        return self.engine.start()
```

Prefer composition when "is a" does not clearly fit. Deep inheritance trees
are hard to change.

## Dataclasses

A **dataclass** writes `__init__`, `__repr__` and `__eq__` for you, from a
list of fields:

```python
from dataclasses import dataclass, field


@dataclass
class Product:
    name: str
    price: float
    tags: list = field(default_factory=list)   # safe mutable default


p = Product("Pen", 1.5)
print(p)                            # Product(name='Pen', price=1.5, tags=[])
print(p == Product("Pen", 1.5))     # True
```

The `name: str` lines are **type annotations**. They are required for
dataclass fields. You will learn more about them in topic 18.

Options:

- `@dataclass(frozen=True)` makes instances immutable (and hashable).
- `@dataclass(order=True)` adds `<`, `>` and so on, comparing fields in order.

## Common mistakes

- **Forgetting `self`.** Every method needs `self` as its first parameter.
- **Forgetting to call `super().__init__()`** in a subclass that has its own
  `__init__`. The parent's attributes are then missing.
- **Mutable class attributes.** `items = []` in the class body is shared by
  all instances. Create lists in `__init__`.
- **Using inheritance for code reuse only.** If it is not an "is a"
  relationship, use composition.
- **Writing getters and setters for everything.** Use plain attributes, and
  switch to a property only when you need logic.

## Best practices

- Keep classes small, with one clear job.
- Write a helpful `__repr__`.
- Validate data in `__init__` or in property setters.
- Use dataclasses for classes that mainly hold data.
- Prefer composition over deep inheritance.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 02_intermediate/13_oop
```

## Interview questions

1. **What is the difference between a class and an object?**
   A class is a blueprint. An object is one instance created from it, with
   its own attribute values.

2. **What is `self`?**
   The instance the method was called on. Python passes it as the first
   argument automatically.

3. **What is the difference between `@classmethod` and `@staticmethod`?**
   A class method receives the class as `cls` and is often used as an
   alternative constructor. A static method receives nothing automatically;
   it is a plain function grouped inside the class.

4. **What is the difference between inheritance and composition?**
   Inheritance models "is a" and reuses a parent's behaviour. Composition
   models "has a" and builds objects from other objects. Composition is
   usually more flexible.

5. **What does `@dataclass` generate?**
   By default `__init__`, `__repr__` and `__eq__`. With options it can also
   generate ordering methods, `__hash__` and immutability.

## Summary

- A class is a blueprint; objects are instances. `__init__` sets attributes.
- Methods take `self`. Dunder methods like `__repr__` customise behaviour.
- Properties add logic to attribute access.
- Inheritance reuses and overrides behaviour; `super()` calls the parent.
- Abstract base classes define required methods.
- Prefer composition, and use dataclasses for data-holding classes.
