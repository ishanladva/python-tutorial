"""Solutions for topic 17: Decorators and context managers.

Try the exercises yourself before you read these.
"""

import functools
import time
from contextlib import contextmanager

# ---------- Easy ----------


def uppercase_result(func):
    """Decorator: turn the (string) result of func into uppercase."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()

    return wrapper


def count_calls(func):
    """Decorator: count how many times the function is called."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


class Timer:
    """Context manager: measure the time a with-block takes."""

    def __enter__(self):
        self.start = time.perf_counter()
        self.elapsed = 0.0
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = time.perf_counter() - self.start
        return False  # never hide exceptions


# ---------- Medium ----------


def repeat(times):
    """Decorator factory: call the function `times` times."""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]

        return wrapper

    return decorator


def retry(times, exceptions=(Exception,)):
    """Decorator factory: retry the function if it raises."""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise  # out of attempts: re-raise the last error

        return wrapper

    return decorator


_MISSING = object()  # a unique marker for "the attribute did not exist"


@contextmanager
def temporary_attribute(obj, name, value):
    """Context manager: set an attribute for the duration of a block."""
    old = getattr(obj, name, _MISSING)
    setattr(obj, name, value)
    try:
        yield obj
    finally:
        if old is _MISSING:
            delattr(obj, name)
        else:
            setattr(obj, name, old)


# ---------- Hard ----------


def memoize(func):
    """Decorator: remember results for each set of arguments."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in wrapper.cache:
            wrapper.cache[key] = func(*args, **kwargs)
        return wrapper.cache[key]

    wrapper.cache = {}
    wrapper.cache_clear = wrapper.cache.clear
    return wrapper


class Transaction:
    """Context manager: keep changes to a dict only if the block succeeds."""

    def __init__(self, data):
        self.data = data

    def __enter__(self):
        self.working = dict(self.data)
        return self.working

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            # Commit: make data look exactly like the working copy.
            self.data.clear()
            self.data.update(self.working)
        # Roll back by doing nothing. Returning False lets the error continue.
        return False
