# 18 Type Hints

## What it is

A **type hint** (or **type annotation**) tells readers and tools what type a
value should have:

```python
def greet(name: str, times: int = 1) -> str:
    return " ".join([f"Hello, {name}!"] * times)
```

- `name: str` means "`name` should be a string".
- `-> str` means "this function returns a string".

Python itself **does not check** type hints when the code runs. A separate
tool, called a **static type checker** (such as **mypy** or **pyright**),
reads the code without running it and reports mistakes. "Static" means
"without running the program".

## Why it matters

- Editors use hints for better autocomplete and instant error highlighting.
- Type checkers find bugs before you run the code, such as passing `None`
  where a string is required.
- Hints are documentation that never goes out of date.
- Large codebases become much safer to change.

From now on, all code in this course uses type hints.

## Basic annotations

```python
age: int = 30
price: float = 9.99
name: str = "Ana"
active: bool = True


def area(width: float, height: float) -> float:
    return width * height


def log(message: str) -> None:   # returns nothing
    print(message)
```

An `int` is accepted where a `float` is expected.

## Collections

Put the type of the items in square brackets:

```python
scores: list[int] = [90, 85]
point: tuple[float, float] = (1.0, 2.5)
values: tuple[int, ...] = (1, 2, 3)      # any length
ages: dict[str, int] = {"Ana": 30}
tags: set[str] = {"python"}
```

## Unions and optional values

`X | Y` means "either X or Y". `X | None` means "an X, or `None`". This is
the most common union:

```python
def find(users: list[str], name: str) -> int | None:
    for index, user in enumerate(users):
        if user == name:
            return index
    return None
```

Older code writes `Optional[int]` or `Union[int, str]` from the `typing`
module. They mean the same thing.

A type checker forces you to handle `None` before using the value:

```python
index = find(users, "Ana")
if index is not None:
    print(users[index])   # safe: index is an int here
```

This is called **narrowing**: after the check, the checker knows the exact
type.

## Abstract collection types

For parameters, accept the most general type that works. The module
`collections.abc` has these:

| Type | Accepts | Use when you only... |
|---|---|---|
| `Iterable[T]` | lists, tuples, sets, generators, ... | loop over it |
| `Sequence[T]` | lists, tuples, strings | index it or call `len()` |
| `Mapping[K, V]` | dicts and similar | read keys and values |
| `Callable[[int, str], bool]` | functions | call it |

```python
from collections.abc import Callable, Iterable


def total(numbers: Iterable[float]) -> float:
    return sum(numbers)


def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)
```

For return values, be specific: return `list[int]`, not `Iterable[int]`.

## `Any`

`Any` turns type checking off for a value. Use it only when you cannot
describe the type (for example, data from `json.loads`).

```python
from typing import Any

def load(text: str) -> Any: ...
```

## Type aliases

Give a long type a short name with the `type` statement (Python 3.12+):

```python
type Point = tuple[float, float]
type Matrix = list[list[float]]


def distance(a: Point, b: Point) -> float: ...
```

## `Literal` and `Final`

```python
from typing import Final, Literal

Mode = Literal["r", "w", "a"]     # only these exact values
MAX_SIZE: Final = 100             # must not be reassigned


def open_file(path: str, mode: Mode = "r") -> None: ...
```

## `TypedDict`

A `TypedDict` describes a dictionary with fixed keys, such as JSON data:

```python
from typing import TypedDict


class Movie(TypedDict):
    title: str
    year: int


movie: Movie = {"title": "Up", "year": 2009}
```

At runtime it is still a plain `dict`.

## Generics

A **generic** function or class works with any type, while keeping track of
which one. Python 3.12 added a short syntax with square brackets after the
name. `T` is a **type parameter**: a placeholder for a type.

```python
from collections.abc import Sequence


def first[T](items: Sequence[T]) -> T:
    return items[0]


n = first([1, 2, 3])     # the checker knows n is an int
s = first("abc")         # s is a str


class Box[T]:
    def __init__(self, item: T) -> None:
        self.item = item

    def get(self) -> T:
        return self.item
```

## Protocols

A **protocol** describes what an object must be able to **do**, not what
class it comes from. This is called **structural typing** (or "duck typing"
for the type checker: if it has an `area()` method, it counts).

```python
from typing import Protocol, runtime_checkable


@runtime_checkable
class HasArea(Protocol):
    def area(self) -> float: ...


class Square:                    # no inheritance needed
    def __init__(self, side: float) -> None:
        self.side = side

    def area(self) -> float:
        return self.side**2


def describe(shape: HasArea) -> str:
    return f"area {shape.area()}"


print(isinstance(Square(2), HasArea))   # True, thanks to @runtime_checkable
```

## Classes and `Self`

```python
from typing import Self


class Builder:
    def __init__(self) -> None:
        self.parts: list[str] = []

    def add(self, part: str) -> Self:   # returns the same type
        self.parts.append(part)
        return self
```

## Running a type checker

```bash
pip install mypy
mypy my_file.py
```

```python
def double(n: int) -> int:
    return n * 2

double("hi")   # mypy: Argument 1 has incompatible type "str"; expected "int"
```

`reveal_type(x)` asks mypy to print the type it inferred for `x`.

You can read hints at runtime with `typing.get_type_hints(func)`. The tests
for this topic use it.

## Gradual typing

You do not have to annotate everything at once. Code without hints is
treated as `Any`. Add hints step by step, starting with function
signatures. This approach is called **gradual typing**.

## Common mistakes

- **Expecting Python to enforce hints.** `greet(42)` still runs. Only the
  type checker complains.
- **Mutable defaults with hints.** `def f(items: list[int] = [])` has the same
  bug as in topic 08. Use `items: list[int] | None = None`.
- **Forgetting `| None`.** If a function can return `None`, say so.
- **Using `list` for parameters that could be any iterable.** Prefer
  `Iterable` or `Sequence`.
- **Using `Any` everywhere.** It silently disables checking.

## Best practices

- Annotate every function's parameters and return value.
- Accept general types (`Iterable`, `Mapping`), return specific types
  (`list`, `dict`).
- Use `X | None` and handle `None` explicitly.
- Run mypy or pyright in CI.
- Use `TypedDict` or dataclasses for structured data instead of
  `dict[str, Any]`.

## Exercises

Open [exercises.py](exercises.py). Most exercises ask you to **add** type
hints as well as code. The tests check the hints with
`typing.get_type_hints`. Check your work with:

```bash
pytest 02_intermediate/18_type_hints
mypy 02_intermediate/18_type_hints/exercises.py
```

## Interview questions

1. **Does Python enforce type hints at runtime?**
   No. Hints are stored in `__annotations__` but ignored by the
   interpreter. Static checkers such as mypy or pyright use them.

2. **What is the difference between `list[int]` and `Sequence[int]`?**
   `list[int]` accepts only lists. `Sequence[int]` accepts any read-only
   indexable sequence, such as lists and tuples. Prefer the general type for
   parameters.

3. **How do you write a type for "a string or None"?**
   `str | None` (or `Optional[str]` in older code).

4. **What is a `Protocol`?**
   A type that describes required methods or attributes. Any class that has
   them matches, without inheriting from the protocol.

5. **What is a generic function?**
   A function with a type parameter, such as `def first[T](items:
   Sequence[T]) -> T`, so the checker knows the return type matches the
   item type.

## Summary

- Hints describe types: `x: int`, `def f(a: str) -> bool`.
- Python ignores them at runtime; mypy and pyright check them.
- Use `list[int]`, `dict[str, int]`, `X | None`, `Iterable`, `Callable`.
- `TypedDict`, `Literal`, `Final` and `type` aliases describe data precisely.
- Generics (`def f[T]`) and protocols make reusable, type-safe code.
