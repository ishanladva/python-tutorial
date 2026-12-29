# Exercises for topic 03: Operators.
# Replace each "pass" with your answer, then run:
#     pytest 01_beginner/03_operators
#
# You do not need "if" for any of these. Each answer fits on one line.


# ---------- Easy ----------


def add(a, b):
    """Return the sum of two numbers.

    Input: two numbers a and b.
    Output: a + b.
    Sample: add(2, 3) -> 5
    """
    # Write your code here.
    pass


def rectangle_area(width, height):
    """Return the area of a rectangle.

    Input: the width and the height.
    Output: width multiplied by height.
    Sample: rectangle_area(4, 5) -> 20
    """
    # Write your code here.
    pass


def is_even(n):
    """Return True if a whole number is even, otherwise False.

    Input: a whole number n.
    Output: True or False.
    Sample: is_even(4) -> True
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit.

    Formula: fahrenheit = celsius * 9 / 5 + 32

    Input: a temperature in Celsius.
    Output: the temperature in Fahrenheit.
    Sample: celsius_to_fahrenheit(100) -> 212.0
    """
    # Write your code here.
    pass


def minutes_to_text(total_minutes):
    """Turn a number of minutes into hours and minutes.

    Input: a whole number of minutes, 0 or more.
    Output: a string in the form "<hours>h <minutes>m".
    Sample: minutes_to_text(125) -> "2h 5m"
    """
    # Write your code here.
    pass


def is_in_range(value, low, high):
    """Return True if value is between low and high, including both ends.

    Input: three numbers: value, low and high.
    Output: True or False.
    Sample: is_in_range(5, 1, 10) -> True
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def is_leap_year(year):
    """Return True if a year is a leap year.

    A year is a leap year if it can be divided by 4, except years that can
    be divided by 100. But years that can be divided by 400 are leap years.

    Input: a year as a whole number.
    Output: True or False.
    Sample: is_leap_year(2024) -> True, is_leap_year(1900) -> False
    """
    # Write your code here.
    pass


def boxes_needed(items, per_box):
    """Return how many boxes you need to pack all the items.

    Every box holds at most per_box items. A part-full box still counts.

    Input: the number of items (0 or more) and the box size (1 or more).
    Output: the number of boxes as a whole number.
    Sample: boxes_needed(10, 3) -> 4
    """
    # Write your code here.
    pass
