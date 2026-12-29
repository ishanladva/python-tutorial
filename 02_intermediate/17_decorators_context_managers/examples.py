"""Examples for topic 17: Decorators and context managers.

Run this file with: python examples.py
"""

import functools
import io
import time
from contextlib import contextmanager, redirect_stdout, suppress
from pathlib import Path

# ---------- A first decorator ----------


def shout(func):
    """Make a function's string result uppercase."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()

    return wrapper


@shout
def greet(name):
    """Return a greeting."""
    return f"hello, {name}"


print(greet("Ana"))
print("Name kept by wraps:", greet.__name__, "-", greet.__doc__)

# ---------- Logging calls ----------


def log_calls(func):
    """Print every call and its result."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  calling {func.__name__} with {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"  {func.__name__} returned {result!r}")
        return result

    return wrapper


@log_calls
def add(a, b=0):
    return a + b


add(2, b=3)

# ---------- A decorator with state ----------


def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


@count_calls
def ping():
    return "pong"


for _ in range(3):
    ping()
print("ping was called", ping.calls, "times")

# ---------- A decorator factory ----------


def repeat(times):
    """Call the function `times` times and return all results."""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]

        return wrapper

    return decorator


@repeat(3)
def wave():
    return "hi"


print("repeat(3):", wave())

# ---------- Stacking ----------


@shout
@repeat(1)
def stacked():
    return "x"


try:
    stacked()  # shout(repeat(1)(stacked)): .upper() on a list fails
except AttributeError as error:
    print("Order matters:", error)

# ---------- A class-based context manager ----------


class Timer:
    """Measure how long a with-block takes."""

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = time.perf_counter() - self.start
        return False


with Timer() as timer:
    total = sum(range(1_000_000))
print(f"Summed in {timer.elapsed:.4f} seconds")

# ---------- __exit__ sees exceptions ----------


class Reporter:
    def __enter__(self):
        print("  enter")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("  exit, exception:", exc_type.__name__ if exc_type else None)
        return exc_type is ZeroDivisionError  # swallow only this one


with Reporter():
    print("  inside")
with Reporter():
    result = 1 / 0
print("ZeroDivisionError was swallowed")

# ---------- @contextmanager ----------


@contextmanager
def tag(name):
    """Print an opening and closing HTML-like tag around the block."""
    print(f"<{name}>")
    try:
        yield name
    finally:
        print(f"</{name}>")


with tag("p") as current:
    print("  inside", current)

# ---------- contextlib helpers ----------

with suppress(FileNotFoundError):
    Path("this-file-does-not-exist.txt").unlink()
print("suppress: no error")

buffer = io.StringIO()
with redirect_stdout(buffer):
    print("captured text")
print("Captured:", buffer.getvalue().strip())
