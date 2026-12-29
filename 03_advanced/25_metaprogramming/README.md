# 25 Metaprogramming

## What it is

**Metaprogramming** is code that works with code: it inspects, creates or
changes functions, classes and attributes while the program runs. You have
already seen some of it: decorators (topic 17) change functions, and
`@dataclass` (topic 13) writes methods for you.

This topic covers:

- dynamic attribute access (`getattr`, `setattr`, `__getattr__`),
- **descriptors**: objects that control attribute access on other classes,
- creating classes dynamically with `type()`,
- class decorators and `__init_subclass__`,
- **metaclasses**: classes whose instances are classes.

## Why it matters

Frameworks rely on metaprogramming. Django models, SQLAlchemy, pydantic,
dataclasses, pytest fixtures and Enum all use these tools to turn short
declarations into rich behaviour. Understanding them helps you use and
debug those frameworks, and occasionally build a small one yourself.

## Classes are objects too

```python
class Dog:
    pass

print(type(Dog))        # <class 'type'>
print(type(Dog()))      # <class '__main__.Dog'>
```

A class is an object created by `type`. That means you can pass classes
around, store them in dicts and even create them at runtime:

```python
def bark(self) -> str:
    return "Woof"

Dog = type("Dog", (object,), {"sound": "woof", "bark": bark})
print(Dog().bark())     # Woof
```

`type(name, bases, namespace)` is exactly what a `class` statement does.

## Dynamic attribute access

| Function | Does |
|---|---|
| `getattr(obj, "name", default)` | read an attribute by name |
| `setattr(obj, "name", value)` | set an attribute by name |
| `hasattr(obj, "name")` | check if it exists |
| `delattr(obj, "name")` | delete it |
| `vars(obj)` | the instance's `__dict__` |
| `dir(obj)` | all attribute names, including inherited ones |

```python
settings = {"debug": True, "level": 3}

class Config: ...

config = Config()
for key, value in settings.items():
    setattr(config, key, value)
print(config.level)   # 3
```

The `inspect` module goes further: `inspect.signature(func)` shows a
function's parameters, and `inspect.getmembers(obj)` lists attributes.

### `__getattr__` and `__getattribute__`

- `__getattr__(self, name)` is called **only when normal lookup fails**. It
  is a safe hook for computed or delegated attributes.
- `__getattribute__(self, name)` is called for **every** attribute access.
  It is easy to break; you rarely need it.

```python
class Proxy:
    def __init__(self, target: object) -> None:
        self._target = target

    def __getattr__(self, name: str) -> object:
        print(f"forwarding {name}")
        return getattr(self._target, name)


print(Proxy("hello").upper())   # forwarding upper / HELLO
```

## Descriptors

A **descriptor** is an object, stored as a class attribute, that defines
`__get__`, `__set__` or `__delete__`. When you access that attribute on an
instance, Python calls the descriptor instead of returning it directly.

```python
class Positive:
    def __set_name__(self, owner: type, name: str) -> None:
        self.name = name                       # called once, at class creation

    def __get__(self, instance: object, owner: type) -> object:
        if instance is None:
            return self                        # accessed on the class
        return instance.__dict__[self.name]

    def __set__(self, instance: object, value: float) -> None:
        if value <= 0:
            raise ValueError(f"{self.name} must be positive")
        instance.__dict__[self.name] = value


class Product:
    price = Positive()                         # a descriptor
    quantity = Positive()

    def __init__(self, price: float, quantity: int) -> None:
        self.price = price                     # calls Positive.__set__
        self.quantity = quantity


Product(9.99, 3)
# Product(-1, 3)   # ValueError: price must be positive
```

- `__set_name__` tells the descriptor which attribute name it was given.
- A descriptor with `__set__` is a **data descriptor**; it wins over the
  instance `__dict__`.
- `property`, methods, `classmethod` and `staticmethod` are all
  descriptors. That is how `self` gets passed to methods.

## Class decorators

A class decorator receives a class and returns a class (usually the same
one, modified):

```python
def register(cls: type) -> type:
    REGISTRY[cls.__name__] = cls
    return cls


@register
class Plugin: ...
```

`@dataclass` is a class decorator.

## `__init_subclass__`

`__init_subclass__` runs on the parent class whenever a **subclass** is
created. It is the simplest way to react to subclassing, for example to
build a registry of plugins:

```python
class Exporter:
    formats: dict[str, type["Exporter"]] = {}

    def __init_subclass__(cls, *, fmt: str, **kwargs: object) -> None:
        super().__init_subclass__(**kwargs)
        Exporter.formats[fmt] = cls


class CsvExporter(Exporter, fmt="csv"): ...
class JsonExporter(Exporter, fmt="json"): ...

print(Exporter.formats)   # {'csv': <class CsvExporter>, 'json': <class JsonExporter>}
```

Keyword arguments in the `class` line are passed to `__init_subclass__`.

## Metaclasses

A **metaclass** is the class of a class. `type` is the default metaclass.
Subclass `type` to control how classes are created or called:

```python
class SingletonMeta(type):
    _instances: dict[type, object] = {}

    def __call__(cls, *args: object, **kwargs: object) -> object:
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Settings(metaclass=SingletonMeta):
    pass


print(Settings() is Settings())   # True
```

- `Meta.__new__(mcs, name, bases, namespace)` runs when a class is
  **created**. You can inspect or change the namespace.
- `Meta.__call__(cls, ...)` runs when the class is **called** to create an
  instance.

Metaclasses are powerful but rarely needed. Prefer, in this order: a
function, a decorator, a class decorator, `__init_subclass__`, and only then
a metaclass.

## Common mistakes

- **Using metaprogramming when plain code would do.** It makes code harder
  to read, debug and type-check.
- **Infinite recursion in `__getattr__` or `__setattr__`**, for example
  reading `self.x` inside `__getattr__` when `x` is not set yet.
- **Storing descriptor values on the descriptor itself.** The descriptor is
  shared by all instances; store values in `instance.__dict__`.
- **Forgetting `super().__init_subclass__(**kwargs)`**, which breaks
  cooperation with other base classes.
- **Mixing metaclasses.** A class cannot have two unrelated metaclasses.

## Best practices

- Choose the simplest tool that works.
- Keep magic in one small, well-tested place, with clear error messages.
- Document what the magic does for users of the class.
- Use `functools.wraps` in decorators and `__set_name__` in descriptors.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 03_advanced/25_metaprogramming
```

## Interview questions

1. **What is a metaclass?**
   The class of a class. It controls how classes are created and called.
   `type` is the default metaclass.

2. **What is a descriptor?**
   An object with `__get__`, `__set__` or `__delete__` that is stored as a
   class attribute and controls access to that attribute on instances.
   `property` is a descriptor.

3. **What is the difference between `__getattr__` and `__getattribute__`?**
   `__getattribute__` runs for every attribute access. `__getattr__` runs
   only when the normal lookup fails.

4. **What does `__init_subclass__` do?**
   It is a hook on a base class that runs each time a subclass is defined,
   receiving any keyword arguments from the `class` statement. It is often
   used for registries and validation.

5. **How can you create a class without a `class` statement?**
   Call `type(name, bases, namespace)`, for example
   `type("Point", (), {"x": 0})`.

## Summary

- Classes are objects created by `type`; you can create them at runtime.
- `getattr`, `setattr`, `vars` and `inspect` work with attributes by name.
- Descriptors (`__get__`, `__set__`, `__set_name__`) power properties and
  validation.
- Class decorators and `__init_subclass__` customise classes simply.
- Metaclasses control class creation; use them last.
