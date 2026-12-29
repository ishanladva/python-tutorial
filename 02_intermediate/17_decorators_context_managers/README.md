# 17 Decorators and Context Managers

## What it is

- A **decorator** is a function that takes a function and returns a new
  function with extra behaviour. You apply it with `@` above a `def`.
- A **context manager** is an object that sets something up and cleans it
  up again, used with the `with` statement.

You have already used both: `@property` and `@dataclass` (topic 13) are
decorators, and `with open(...)` (topic 10) uses a context manager.

## Why it matters

Both let you add behaviour **around** code without repeating yourself:

- decorators: logging, timing, caching, retrying, access checks;
- context managers: closing files, releasing locks, rolling back database
  transactions, restoring settings.

## Decorators step by step

A decorator relies on two ideas from topic 08: functions are values, and
inner functions can remember outer variables (closures).

```python
def shout(func):
    def wrapper():
        return func().upper()
    return wrapper


def greet():
    return "hello"


greet = shout(greet)   # replace greet with the wrapped version
print(greet())         # HELLO
```

The `@` syntax does the same assignment for you:

```python
@shout
def greet():
    return "hello"
```

## Accepting any arguments

Use `*args` and `**kwargs` so the wrapper works with any function:

```python
import functools


def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result!r}")
        return result
    return wrapper


@log_calls
def add(a, b):
    return a + b
```

`functools.wraps(func)` copies the name and docstring of `func` onto the
wrapper. Without it, `add.__name__` would be `"wrapper"`. Always use it.

## Decorators with state

A wrapper is an object, so you can attach attributes to it:

```python
def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper
```

## Decorators with arguments

To write `@repeat(3)`, you need one more level: a function that **returns**
a decorator. This outer function is often called a **decorator factory**.

```python
def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator


@repeat(3)
def roll():
    return 6
```

`@repeat(3)` first calls `repeat(3)`, which returns `decorator`, which is
then applied to `roll`.

## Stacking decorators

Decorators are applied from the bottom up:

```python
@a
@b
def f(): ...
# same as: f = a(b(f))
```

## Built-in decorators you should know

| Decorator | Purpose |
|---|---|
| `@property` | computed attributes (topic 13) |
| `@classmethod`, `@staticmethod` | alternative method types (topic 13) |
| `@dataclass` | generates class methods (topic 13) |
| `@functools.cache`, `@functools.lru_cache` | remember results (topic 24) |
| `@functools.wraps` | used inside your own decorators |

## Context managers and `with`

```python
with open("notes.txt", encoding="utf-8") as file:
    data = file.read()
# the file is closed here, even if an exception happened
```

A context manager is any object with two methods. Together they form the
**context manager protocol**:

- `__enter__(self)` runs at the start. Its return value goes into the
  variable after `as`.
- `__exit__(self, exc_type, exc_value, traceback)` runs at the end, always.
  If the block raised an exception, the three arguments describe it;
  otherwise they are all `None`. Return `True` to **swallow** the
  exception; return `False` or `None` to let it continue.

```python
import time


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = time.perf_counter() - self.start
        return False   # do not hide exceptions


with Timer() as timer:
    sum(range(1_000_000))
print(f"{timer.elapsed:.4f} seconds")
```

## `contextlib.contextmanager`

For simple cases, a generator function is shorter. Everything before `yield`
is the setup, the yielded value goes to `as`, and everything after `yield`
is the clean-up. Use `try`/`finally` so the clean-up runs even on errors:

```python
from contextlib import contextmanager
import os


@contextmanager
def changed_directory(path):
    old = os.getcwd()
    os.chdir(path)
    try:
        yield path
    finally:
        os.chdir(old)
```

## Handy tools in `contextlib`

| Tool | Purpose |
|---|---|
| `suppress(FileNotFoundError)` | ignore a specific exception |
| `redirect_stdout(buffer)` | capture `print()` output |
| `closing(obj)` | call `obj.close()` at the end |
| `ExitStack()` | manage a changing number of context managers |

```python
from contextlib import suppress
from pathlib import Path

with suppress(FileNotFoundError):
    Path("maybe.txt").unlink()
```

You can also open several context managers in one `with`:

```python
with open("in.txt") as source, open("out.txt", "w") as target:
    target.write(source.read())
```

## Common mistakes

- **Forgetting `@functools.wraps`.** The decorated function loses its name
  and docstring.
- **Forgetting to return the result** in the wrapper. The decorated function
  then returns `None`.
- **Calling the function in the decorator** instead of returning a wrapper:
  `return func()` instead of `return wrapper`.
- **Mixing up `@repeat` and `@repeat(3)`.** A decorator factory must be
  called.
- **No `try`/`finally` around `yield`** in a `@contextmanager`. The
  clean-up is skipped when the block raises.
- **Returning `True` from `__exit__` by accident.** It hides every exception.

## Best practices

- Always use `functools.wraps` in decorators.
- Keep decorators small and focused on one concern.
- Use `with` for anything that must be cleaned up.
- Prefer `@contextmanager` for simple context managers and a class when you
  need state or reuse.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 02_intermediate/17_decorators_context_managers
```

## Interview questions

1. **What is a decorator?**
   A callable that takes a function and returns a replacement function,
   usually a wrapper that adds behaviour before or after the original call.

2. **Why use `functools.wraps`?**
   It copies metadata such as `__name__`, `__doc__` and `__wrapped__` from
   the original function to the wrapper, which keeps debugging, help and
   introspection correct.

3. **How do you write a decorator that takes arguments?**
   Write a factory function that takes the arguments and returns the actual
   decorator, which in turn returns the wrapper.

4. **What methods does a context manager need?**
   `__enter__` and `__exit__`. `__exit__` always runs and receives
   information about any exception from the block.

5. **How does `@contextmanager` work?**
   It turns a generator function into a context manager: the code before
   `yield` runs on enter, the yielded value is bound by `as`, and the code
   after `yield` runs on exit.

## Summary

- Decorators wrap functions: `@deco` means `f = deco(f)`.
- Use `*args, **kwargs` and `functools.wraps` in every wrapper.
- A decorator factory (`@repeat(3)`) adds a level that receives arguments.
- Context managers set up and clean up with `__enter__` and `__exit__`.
- `@contextmanager` builds a context manager from a generator; use
  `try`/`finally` around `yield`.
