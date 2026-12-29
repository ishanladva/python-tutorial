"""Exercises for topic 17: Decorators and context managers.

Replace each "pass" with your answer, then run:
    pytest 02_intermediate/17_decorators_context_managers

Use functools.wraps in every decorator.
"""

import functools  # noqa: F401 (you will need it below)
import time  # noqa: F401 (you will need it below)
from contextlib import contextmanager  # noqa: F401 (you will need it below)

# ---------- Easy ----------


def uppercase_result(func):
    """Decorator: turn the (string) result of func into uppercase.

    Sample:
        @uppercase_result
        def hi(name): return f"hi {name}"
        hi("ana") -> "HI ANA"
    """
    # Write your code here.
    pass


def count_calls(func):
    """Decorator: count how many times the function is called.

    The wrapper has an attribute .calls that starts at 0. Keep the original
    function's __name__ and __doc__.

    Sample: after calling the decorated function twice, func.calls == 2
    """
    # Write your code here.
    pass


class Timer:
    """Context manager: measure the time a with-block takes.

    Use time.perf_counter(). __enter__ returns the Timer itself. After the
    block, .elapsed holds the number of seconds as a float. Exceptions from
    the block must not be hidden.

    Sample:
        with Timer() as t:
            time.sleep(0.1)
        t.elapsed -> about 0.1
    """

    # Write your code here.
    pass


# ---------- Medium ----------


def repeat(times):
    """Decorator factory: call the function `times` times.

    The decorated function returns a list of all the results.

    Sample:
        @repeat(3)
        def one(): return 1
        one() -> [1, 1, 1]
    """
    # Write your code here.
    pass


def retry(times, exceptions=(Exception,)):
    """Decorator factory: retry the function if it raises.

    Call the function up to `times` times in total. Retry only when it
    raises one of the exception types in `exceptions`. Return the first
    successful result. If every attempt fails, raise the last exception.
    Other exception types are raised at once.

    Sample:
        @retry(3, exceptions=(ConnectionError,))
        def fetch(): ...
    """
    # Write your code here.
    pass


def temporary_attribute(obj, name, value):
    """Context manager (use @contextmanager): set an attribute for a block.

    Inside the block, obj.<name> is value. Afterwards, restore the old
    value, or delete the attribute if it did not exist before. Restore it
    even if the block raises an exception. The context manager yields obj.

    Sample:
        with temporary_attribute(settings, "debug", True):
            settings.debug -> True
        settings.debug -> the old value again
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def memoize(func):
    """Decorator: remember results, so each set of arguments runs only once.

    The wrapper has:
        .cache          a dict that maps the arguments to results
        .cache_clear()  a function that empties the cache
    Support positional and keyword arguments. Use the tuple
    (args, tuple(sorted(kwargs.items()))) as the cache key.

    Sample:
        @memoize
        def slow_square(n): ...
        slow_square(4); slow_square(4)  # the body runs only once
    """
    # Write your code here.
    pass


class Transaction:
    """Context manager: change a dict, but keep the changes only on success.

    Transaction(data)
        __enter__ returns a COPY of data. The block changes the copy.
        On success, data is updated to match the copy exactly (keys that
        were deleted from the copy are deleted from data too).
        If the block raises, data stays unchanged and the exception
        continues.

    Sample:
        accounts = {"ana": 10}
        with Transaction(accounts) as tx:
            tx["ana"] -= 5
        accounts -> {"ana": 5}
    """

    # Write your code here.
    pass
