"""Solutions for topic 08: Functions.

Try the exercises yourself before you read these.
"""

# ---------- Easy ----------


def square(n):
    """Return n multiplied by itself."""
    return n * n


def greet(name, greeting="Hello"):
    """Return a greeting for a person."""
    # The default value is used when the caller leaves greeting out.
    return f"{greeting}, {name}!"


def min_max(numbers):
    """Return the smallest and the largest number of a list."""
    # Two values separated by a comma are returned as a tuple.
    return min(numbers), max(numbers)


# ---------- Medium ----------


def average(*numbers):
    """Return the average of any number of arguments."""
    # numbers is a tuple. An empty tuple is falsy.
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


def build_profile(name, **details):
    """Build a dictionary that describes a person."""
    # details is already a dictionary of the keyword arguments.
    profile = {"name": name}
    for key, value in details.items():
        profile[key] = value
    return profile


def apply_twice(func, value):
    """Call a function on a value, then call it again on the result."""
    return func(func(value))


# ---------- Hard ----------


def make_counter():
    """Return a counter function."""
    count = 0

    def counter():
        # nonlocal lets the inner function change count in make_counter.
        nonlocal count
        count += 1
        return count

    # Return the function itself, without calling it.
    return counter


def compose(f, g):
    """Return a new function that calls g first and then f."""

    def composed(x):
        return f(g(x))

    return composed
