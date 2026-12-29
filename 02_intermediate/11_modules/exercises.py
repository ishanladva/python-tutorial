"""Exercises for topic 11: Modules.

Replace each "pass" with your answer, then run:
    pytest 02_intermediate/11_modules

Use the standard library. Add the imports you need at the top of the file.
"""

# ---------- Easy ----------


def circle_area(radius):
    """Return the area of a circle. Use math.pi.

    Input: a radius, 0 or more.
    Output: pi * radius ** 2.
    Sample: circle_area(1) -> 3.141592653589793
    """
    # Write your code here.
    pass


def hypotenuse(a, b):
    """Return the length of the long side of a right-angled triangle.

    Use a function from the math module.

    Input: the two short sides a and b.
    Output: the square root of a ** 2 + b ** 2.
    Sample: hypotenuse(3, 4) -> 5.0
    """
    # Write your code here.
    pass


def days_between(start, end):
    """Return the number of days from one date to another.

    Input: two datetime.date objects.
    Output: a whole number. It is negative if end is before start.
    Sample: days_between(date(2026, 12, 29), date(2027, 1, 1)) -> 3
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def most_common_words(text, n):
    """Return the n most common words in a text. Use collections.Counter.

    Count words in lowercase. Words are separated by spaces.

    Input: a string and a whole number n.
    Output: a list of (word, count) tuples, most common first. Words with
    the same count keep the order in which they first appear.
    Sample: most_common_words("a b a c b a", 2) -> [("a", 3), ("b", 2)]
    """
    # Write your code here.
    pass


def group_by_first_letter(words):
    """Group words by their first letter. Use collections.defaultdict.

    Input: a list of non-empty strings.
    Output: a normal dict that maps each lowercase first letter to a list
    of words, in input order.
    Sample: group_by_first_letter(["apple", "Avocado", "banana"])
        -> {"a": ["apple", "Avocado"], "b": ["banana"]}
    """
    # Write your code here.
    pass


def roll_dice(count, seed):
    """Roll a six-sided die several times, with a fixed seed.

    Create random.Random(seed) and call its randint(1, 6) once per roll.
    The same seed must always give the same rolls.

    Input: the number of rolls and a seed.
    Output: a list of whole numbers from 1 to 6.
    Sample: len(roll_dice(5, 42)) -> 5
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def days_until_birthday(today, birthday):
    """Return the number of days until the next birthday.

    Only the month and day of birthday matter. If the birthday is today,
    return 0. Someone born on 29 February celebrates on 1 March in years
    that are not leap years. Hint: calendar.isleap(year).

    Input: two datetime.date objects.
    Output: a whole number from 0 to 365.
    Sample: days_until_birthday(date(2026, 12, 29), date(1990, 1, 1)) -> 3
    """
    # Write your code here.
    pass


def load_attribute(path):
    """Import a module and return one of its attributes, from a string.

    The path is a module name and an attribute name, separated by the last
    dot. Use importlib.import_module() and getattr().
    Raise ValueError if the path has no dot. Let ImportError (missing module)
    and AttributeError (missing attribute) happen normally.

    Input: a string such as "math.sqrt" or "os.path.join".
    Output: the attribute.
    Sample: load_attribute("math.sqrt")(16) -> 4.0
    """
    # Write your code here.
    pass
