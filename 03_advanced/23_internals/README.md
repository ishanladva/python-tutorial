# 23 Internals

## What it is

This topic looks under the hood of Python:

- how **names** and **objects** relate,
- how Python manages **memory** with reference counting and a garbage
  collector,
- the **data model**: the special (dunder) methods that let your own classes
  work with `+`, `len()`, `for`, `==`, `in` and more.

Most details describe **CPython**, the standard implementation of Python.

## Why it matters

Understanding internals explains surprising behaviour ("why did my list
change?"), helps you avoid memory leaks and lets you write classes that feel
like built-in types.

## Everything is an object

Numbers, strings, functions, classes and modules are all objects. Every
object has:

- an **identity**: `id(obj)`, unique while the object is alive,
- a **type**: `type(obj)`,
- a **value**.

## Names point to objects

A variable is a **name** that refers to an object. Assignment never copies;
it binds another name to the same object:

```python
a = [1, 2]
b = a              # b and a refer to the SAME list
b.append(3)
print(a)           # [1, 2, 3]
print(a is b)      # True: same identity
print(a == [1, 2, 3], a is [1, 2, 3])   # True False
```

- `==` compares **values** (it calls `__eq__`).
- `is` compares **identity** (same object).

### Arguments are passed by object reference

A function receives references to the caller's objects. It can **mutate** a
mutable argument, but rebinding the parameter does not affect the caller:

```python
def change(items: list[int]) -> None:
    items.append(99)   # visible to the caller
    items = [0]        # only rebinds the local name


numbers = [1]
change(numbers)
print(numbers)         # [1, 99]
```

### Copies

```python
import copy

nested = [[1, 2], [3]]
shallow = copy.copy(nested)      # new outer list, same inner lists
deep = copy.deepcopy(nested)     # copies everything, recursively
nested[0].append(9)
print(shallow[0], deep[0])       # [1, 2, 9] [1, 2]
```

## Mutable and immutable types

| Immutable | Mutable |
|---|---|
| `int`, `float`, `bool`, `str`, `bytes`, `tuple`, `frozenset`, `None` | `list`, `dict`, `set`, `bytearray`, most user classes |

"Changing" an immutable object really creates a new one: `s += "x"` binds
`s` to a new string.

Only **hashable** objects can be dict keys or set members. Immutable
built-ins are hashable (a tuple only if all its items are).

### Caching is an implementation detail

CPython reuses some immutable objects to save memory: small integers
(-5 to 256) and many short strings. So `a is b` may be `True` for two equal
small numbers. Never rely on this. Use `==` for values, and `is` only for
`None`, `True` and `False`.

## Memory management

### Reference counting

CPython counts how many references point to each object. When the count
drops to zero, the object is freed immediately.

```python
import sys

data = []
print(sys.getrefcount(data))   # 2: "data" plus the temporary argument
alias = data
print(sys.getrefcount(data))   # 3
del alias
print(sys.getrefcount(data))   # 2
```

`del name` removes a **name**, not the object. The object dies only when no
references are left.

### The garbage collector

Reference counting cannot free **reference cycles**: objects that refer to
each other.

```python
a = []
a.append(a)    # a list that contains itself
del a          # the count never reaches zero
```

The **cyclic garbage collector** (module `gc`) finds and frees such groups
from time to time. `gc.collect()` runs it now.

### Weak references

A **weak reference** points to an object without keeping it alive. Caches
and registries use them so they do not cause memory leaks:

```python
import weakref

class Session: ...

s = Session()
ref = weakref.ref(s)
print(ref() is s)   # True
del s
print(ref())        # None: the object is gone
```

`weakref.WeakValueDictionary` is a dict whose values disappear when nothing
else uses them.

### Object size and `__slots__`

`sys.getsizeof(obj)` gives the size of one object in bytes (not counting the
objects it refers to). Normal instances store attributes in a dictionary,
`obj.__dict__`. Declaring `__slots__` replaces it with fixed storage. This
saves memory for millions of small objects and prevents new attributes:

```python
class Point:
    __slots__ = ("x", "y")

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y


p = Point(1, 2)
# p.z = 3   # AttributeError: no __dict__, only x and y allowed
```

## The data model

Python's syntax calls **special methods** on your objects. Implement them,
and your class works with the built-in syntax:

| You write | Python calls |
|---|---|
| `repr(x)`, `str(x)` | `x.__repr__()`, `x.__str__()` |
| `x == y`, `x < y` | `x.__eq__(y)`, `x.__lt__(y)` |
| `hash(x)` | `x.__hash__()` |
| `len(x)` | `x.__len__()` |
| `x[i]` | `x.__getitem__(i)` |
| `item in x` | `x.__contains__(item)` |
| `for item in x` | `x.__iter__()` |
| `x + y`, `x * y` | `x.__add__(y)`, `x.__mul__(y)` |
| `3 * x` (when `int` cannot) | `x.__rmul__(3)` |
| `x @ y` | `x.__matmul__(y)` |
| `abs(x)`, `bool(x)` | `x.__abs__()`, `x.__bool__()` |
| `x()` | `x.__call__()` |
| `with x:` | `x.__enter__()`, `x.__exit__(...)` |

```python
class Vector:
    def __init__(self, x: float, y: float) -> None:
        self.x, self.y = x, y

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other: object) -> "Vector":
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self) -> int:
        return hash((self.x, self.y))
```

Rules:

- Return `NotImplemented` (not raise) when you do not support the other
  type. Python then tries the other operand's method, or raises `TypeError`.
- Objects that are equal must have equal hashes. If you define `__eq__`
  without `__hash__`, instances become unhashable.
- `functools.total_ordering` fills in `<=`, `>` and `>=` from `__eq__` and
  `__lt__`.
- `__getitem__` receives an `int`, a `slice` (for `x[1:3]`) or a tuple
  (for `x[1, 2]`).

## Peeking at bytecode

CPython compiles your code to **bytecode**, a list of simple instructions.
The `dis` module shows it:

```python
import dis

dis.dis(lambda a, b: a + b)
```

## Common mistakes

- **Assuming assignment copies.** Use `.copy()`, `list(x)` or `copy.deepcopy`.
- **Using `is` to compare numbers or strings.** Use `==`.
- **Defining `__eq__` but forgetting `__hash__`** when objects should be
  dict keys.
- **Raising `TypeError` in `__add__`** instead of returning `NotImplemented`.
- **Mutating objects used as dict keys** (or a hash that depends on mutable
  fields).
- **Caches that hold strong references forever.** Use `weakref` or a size
  limit.

## Best practices

- Write a clear `__repr__` for every class.
- Keep `__eq__` and `__hash__` consistent; base them on immutable fields.
- Use `__slots__` only when you have very many instances.
- Use `copy.deepcopy` deliberately; it can be slow.
- Measure memory with `sys.getsizeof` and `tracemalloc` instead of guessing.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 03_advanced/23_internals
```

## Interview questions

1. **What is the difference between `is` and `==`?**
   `is` checks whether two references point to the same object. `==` checks
   whether the values are equal, by calling `__eq__`.

2. **How does CPython free memory?**
   Mainly by reference counting: an object is freed when its count reaches
   zero. A cyclic garbage collector also frees groups of objects that refer
   to each other.

3. **Is Python pass-by-value or pass-by-reference?**
   Neither exactly: it passes references to objects ("pass by object
   reference"). Mutating an argument is visible to the caller; rebinding the
   parameter is not.

4. **What does `__slots__` do?**
   It replaces the per-instance `__dict__` with fixed attribute storage,
   which saves memory and prevents adding undeclared attributes.

5. **Why must equal objects have equal hashes?**
   Dicts and sets find items by hash first, then compare with `==`. If equal
   objects had different hashes, lookups would miss existing keys.

## Summary

- Names refer to objects; assignment never copies. `is` = identity,
  `==` = value.
- CPython uses reference counting plus a cyclic garbage collector; `weakref`
  avoids keeping objects alive.
- Mutable vs immutable and hashability decide what can be a dict key.
- Dunder methods connect your classes to Python's syntax; return
  `NotImplemented` for unsupported types.
- `__slots__`, `sys.getsizeof` and `dis` help you look deeper.
