"""Examples for topic 08: Functions.

Run this file with: python examples.py
"""

# ---------- Defining and calling ----------


def say_hello():
    """Print a greeting."""
    print("Hello!")


say_hello()

# ---------- Parameters and return values ----------


def square(n):
    """Return n multiplied by itself."""
    return n * n


print("square(4) =", square(4))


def min_max(numbers):
    """Return the smallest and the largest number as a tuple."""
    return min(numbers), max(numbers)


low, high = min_max([3, 1, 4, 1, 5])
print("low:", low, "high:", high)


def no_return():
    """Do nothing and return nothing."""


print("no_return() gives:", no_return())  # None

# ---------- Default values and keyword arguments ----------


def greet(name, greeting="Hello"):
    """Return a greeting for name."""
    return f"{greeting}, {name}!"


print(greet("Ana"))
print(greet("Ana", "Welcome"))
print(greet(greeting="Hi", name="Ben"))

# ---------- *args and **kwargs ----------


def total(*numbers):
    """Return the sum of any number of arguments."""
    return sum(numbers)


print("total() =", total())
print("total(1, 2, 3) =", total(1, 2, 3))
values = [4, 5, 6]
print("total(*values) =", total(*values))  # unpack a list into arguments


def describe(**details):
    """Print each keyword argument on its own line."""
    for key, value in details.items():
        print(f"  {key}: {value}")


describe(name="Ana", city="Rome", age=30)

# ---------- Docstrings ----------

print("Docstring of square:", square.__doc__)

# ---------- Scope ----------

TAX_RATE = 0.2  # global constant


def price_with_tax(price):
    """Return the price including tax."""
    tax = price * TAX_RATE  # local variable
    return price + tax


print("price_with_tax(100) =", price_with_tax(100))

# ---------- Functions are values ----------


def shout(text):
    """Return text in uppercase."""
    return text.upper()


def apply(func, value):
    """Call func with value and return the result."""
    return func(value)


print(apply(shout, "hi"))
print(apply(len, "hello"))  # built-in functions work too

# ---------- Closures ----------


def make_multiplier(factor):
    """Return a function that multiplies its argument by factor."""

    def multiply(n):
        return n * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)
print("double(5) =", double(5), "triple(5) =", triple(5))

# ---------- The mutable default trap ----------


def add_item_bad(item, items=[]):  # noqa: B006 (this shows the bug on purpose)
    """Add an item to a list. Buggy: the default list is shared."""
    items.append(item)
    return items


print(add_item_bad("a"))  # ['a']
print(add_item_bad("b"))  # ['a', 'b']  <- surprise!


def add_item(item, items=None):
    """Add an item to a list. Correct: a new list is made each time."""
    if items is None:
        items = []
    items.append(item)
    return items


print(add_item("a"))  # ['a']
print(add_item("b"))  # ['b']
