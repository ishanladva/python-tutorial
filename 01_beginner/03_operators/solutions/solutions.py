# Solutions for topic 03: Operators.
# Try the exercises yourself before you read these.


# ---------- Easy ----------


def add(a, b):
    return a + b


def rectangle_area(width, height):
    return width * height


def is_even(n):
    # An even number has no remainder when divided by 2.
    # The comparison already gives True or False, so return it directly.
    return n % 2 == 0


# ---------- Medium ----------


def celsius_to_fahrenheit(celsius):
    # * and / run before +, so no brackets are needed.
    return celsius * 9 / 5 + 32


def minutes_to_text(total_minutes):
    # // gives the full hours. % gives the minutes that are left over.
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return str(hours) + "h " + str(minutes) + "m"


def is_in_range(value, low, high):
    # A chained comparison reads like maths.
    return low <= value <= high


# ---------- Hard ----------


def is_leap_year(year):
    # Divisible by 4 but not by 100, OR divisible by 400.
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def boxes_needed(items, per_box):
    # Adding (per_box - 1) before floor division rounds up instead of down.
    # 10 items, 3 per box: (10 + 2) // 3 = 4.
    return (items + per_box - 1) // per_box
