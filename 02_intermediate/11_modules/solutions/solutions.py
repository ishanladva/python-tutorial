"""Solutions for topic 11: Modules.

Try the exercises yourself before you read these.
"""

import calendar
import importlib
import math
import random
from collections import Counter, defaultdict
from datetime import date

# ---------- Easy ----------


def circle_area(radius):
    """Return the area of a circle."""
    return math.pi * radius**2


def hypotenuse(a, b):
    """Return the length of the long side of a right-angled triangle."""
    # math.hypot does the square root of the sum of squares for us.
    return math.hypot(a, b)


def days_between(start, end):
    """Return the number of days from one date to another."""
    # Subtracting dates gives a timedelta. .days is a whole number.
    return (end - start).days


# ---------- Medium ----------


def most_common_words(text, n):
    """Return the n most common words in a text."""
    # Counter keeps first-seen order for equal counts.
    return Counter(text.lower().split()).most_common(n)


def group_by_first_letter(words):
    """Group words by their first letter."""
    groups = defaultdict(list)
    for word in words:
        groups[word[0].lower()].append(word)
    # Convert to a normal dict, so missing keys raise KeyError again.
    return dict(groups)


def roll_dice(count, seed):
    """Roll a six-sided die several times, with a fixed seed."""
    # Our own generator: it does not touch the global random state.
    rng = random.Random(seed)
    rolls = []
    for _ in range(count):
        rolls.append(rng.randint(1, 6))
    return rolls


# ---------- Hard ----------


def birthday_in(year, birthday):
    """Return the date of the birthday in a given year."""
    if birthday.month == 2 and birthday.day == 29 and not calendar.isleap(year):
        return date(year, 3, 1)
    return date(year, birthday.month, birthday.day)


def days_until_birthday(today, birthday):
    """Return the number of days until the next birthday."""
    next_birthday = birthday_in(today.year, birthday)
    if next_birthday < today:
        next_birthday = birthday_in(today.year + 1, birthday)
    return (next_birthday - today).days


def load_attribute(path):
    """Import a module and return one of its attributes, from a string."""
    if "." not in path:
        raise ValueError(f"Expected 'module.attribute', got {path}")
    # rpartition splits at the LAST dot: "os.path.join" -> "os.path", "join".
    module_name, _, attribute = path.rpartition(".")
    module = importlib.import_module(module_name)
    return getattr(module, attribute)
