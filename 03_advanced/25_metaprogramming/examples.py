"""Examples for topic 25: Metaprogramming.

Run this file with: python examples.py
"""

import inspect
from typing import Any, ClassVar

# ---------- Classes are objects ----------


class Dog:
    sound = "woof"


print("type(Dog):", type(Dog))


def bark(self: Any) -> str:
    return f"{type(self).__name__} says {self.sound}"


Cat = type("Cat", (object,), {"sound": "meow", "speak": bark})
print(Cat().speak())

# ---------- Dynamic attributes ----------


class Config:
    pass


config = Config()
for key, value in {"debug": True, "level": 3}.items():
    setattr(config, key, value)
print(
    "level:",
    getattr(config, "level".lower()),
    "| missing:",
    getattr(config, "colour", "n/a"),
)
print("vars:", vars(config))
print("hasattr debug:", hasattr(config, "debug"))


def greet(name: str, greeting: str = "Hello", *, loud: bool = False) -> str:
    return f"{greeting}, {name}{'!' if loud else '.'}"


print("signature:", inspect.signature(greet))
for name, parameter in inspect.signature(greet).parameters.items():
    print(f"  {name}: kind={parameter.kind.name}, default={parameter.default!r}")

# ---------- __getattr__ for delegation ----------


class Logged:
    """Forward every attribute to a wrapped object, and log it."""

    def __init__(self, target: object) -> None:
        self._target = target

    def __getattr__(self, name: str) -> Any:
        print(f"  (forwarding .{name})")
        return getattr(self._target, name)


print(Logged("hello").upper())

# ---------- Descriptors ----------


class Positive:
    """A descriptor that only accepts positive numbers."""

    def __set_name__(self, owner: type, name: str) -> None:
        self.name = name

    def __get__(self, instance: object, owner: type) -> Any:
        if instance is None:
            return self
        return instance.__dict__[self.name]

    def __set__(self, instance: object, value: float) -> None:
        if value <= 0:
            raise ValueError(f"{self.name} must be positive, got {value}")
        instance.__dict__[self.name] = value


class Product:
    price = Positive()
    quantity = Positive()

    def __init__(self, price: float, quantity: int) -> None:
        self.price = price
        self.quantity = quantity


item = Product(9.99, 3)
print("Product:", item.price, item.quantity, vars(item))
try:
    item.quantity = 0
except ValueError as error:
    print("Descriptor said:", error)

# Methods are descriptors too: accessing them on an instance binds self.
print("Function on class:", Dog.__dict__.get("sound"), type(Cat.__dict__["speak"]))
print("Bound method:", Cat().speak)

# ---------- Class decorators ----------

REGISTRY: dict[str, type] = {}


def register(cls: type) -> type:
    REGISTRY[cls.__name__.lower()] = cls
    return cls


@register
class Circle:
    pass


@register
class Square:
    pass


print("Registry:", list(REGISTRY))

# ---------- __init_subclass__ ----------


class Exporter:
    formats: ClassVar[dict[str, type["Exporter"]]] = {}
    fmt: ClassVar[str]

    def __init_subclass__(cls, *, fmt: str, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        cls.fmt = fmt
        Exporter.formats[fmt] = cls

    def export(self, data: list[int]) -> str:
        raise NotImplementedError


class CsvExporter(Exporter, fmt="csv"):
    def export(self, data: list[int]) -> str:
        return ",".join(map(str, data))


class LinesExporter(Exporter, fmt="lines"):
    def export(self, data: list[int]) -> str:
        return "\n".join(map(str, data))


for fmt, exporter_class in Exporter.formats.items():
    print(f"{fmt}: {exporter_class().export([1, 2, 3])!r}")

# ---------- Metaclasses ----------


class SingletonMeta(type):
    _instances: ClassVar[dict[type, Any]] = {}

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        if cls not in SingletonMeta._instances:
            SingletonMeta._instances[cls] = super().__call__(*args, **kwargs)
        return SingletonMeta._instances[cls]


class Settings(metaclass=SingletonMeta):
    def __init__(self) -> None:
        print("  Settings created")


print("Same object:", Settings() is Settings())


class UpperAttributesMeta(type):
    """A metaclass that checks the class body when the class is created."""

    def __new__(
        mcs, name: str, bases: tuple[type, ...], namespace: dict[str, Any]
    ) -> type:
        for key in namespace:
            if not key.startswith("__") and key != key.upper():
                raise TypeError(f"{name}.{key}: constants must be UPPER_CASE")
        return super().__new__(mcs, name, bases, namespace)


class Limits(metaclass=UpperAttributesMeta):
    MAX_USERS = 100


try:

    class Broken(metaclass=UpperAttributesMeta):
        max_users = 100

except TypeError as error:
    print("Metaclass said:", error)
