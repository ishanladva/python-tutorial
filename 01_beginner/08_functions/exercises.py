"""Exercises for topic 08: Functions.

Replace each "pass" with your answer, then run:
    pytest 01_beginner/08_functions

Some exercises ask you to add parameters yourself. Read each docstring
carefully.
"""

# ---------- Easy ----------


def square(n):
    """Return n multiplied by itself.

    Input: a number n.
    Output: n * n.
    Sample: square(4) -> 16
    """
    # Write your code here.
    pass


def greet(name, greeting="Hello"):
    """Return a greeting for a person.

    Input: a name, and an optional greeting (default "Hello").
    Output: a string in the form "<greeting>, <name>!".
    Sample: greet("Ana") -> "Hello, Ana!"
            greet("Ana", "Welcome") -> "Welcome, Ana!"
    """
    # Write your code here.
    pass


def min_max(numbers):
    """Return the smallest and the largest number of a list.

    Input: a list with at least one number.
    Output: a tuple (smallest, largest).
    Sample: min_max([3, 1, 4]) -> (1, 4)
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def average(*numbers):
    """Return the average of any number of arguments.

    Input: zero or more numbers, passed as separate arguments.
    Output: their average, or None if no numbers are given.
    Sample: average(1, 2, 3, 4) -> 2.5, average() -> None
    """
    # Write your code here.
    pass


def build_profile(name, **details):
    """Build a dictionary that describes a person.

    Input: a name and any number of keyword arguments.
    Output: a dictionary with the key "name" and every keyword argument.
    Sample: build_profile("Ana", age=30, city="Rome")
        -> {"name": "Ana", "age": 30, "city": "Rome"}
    """
    # Write your code here.
    pass


def apply_twice(func, value):
    """Call a function on a value, then call it again on the result.

    Input: a function that takes one argument, and a value.
    Output: func(func(value)).
    Sample: apply_twice(square, 3) -> 81
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def make_counter():
    """Return a counter function.

    Each call to the returned function gives the next whole number,
    starting at 1. Each counter made by make_counter() counts on its own.

    Input: nothing.
    Output: a function with no parameters.
    Sample:
        counter = make_counter()
        counter() -> 1
        counter() -> 2
    """
    # Write your code here.
    pass


def compose(f, g):
    """Return a new function that calls g first and then f.

    Input: two functions that each take one argument.
    Output: a function h, where h(x) gives f(g(x)).
    Sample: if add_one(x) returns x + 1, then
        add_one_then_square = compose(square, add_one)
        add_one_then_square(2) -> 9
    """
    # Write your code here.
    pass
