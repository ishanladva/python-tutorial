# Exercises for topic 02: Basics.
# Replace each "pass" with your answer, then run:
#     pytest 01_beginner/02_basics
#
# The names inside the brackets (like "text") are the values your code
# receives. Use them like normal variables.


# ---------- Easy ----------


def to_integer(text):
    """Convert a string that holds a whole number into an int.

    Input: a string such as "42".
    Output: the number as an int.
    Sample: to_integer("42") -> 42
    """
    # Write your code here.
    pass


def to_decimal(text):
    """Convert a string that holds a decimal number into a float.

    Input: a string such as "3.5".
    Output: the number as a float.
    Sample: to_decimal("3.5") -> 3.5
    """
    # Write your code here.
    pass


def to_text(value):
    """Convert any value into a string.

    Input: any value, such as 7.
    Output: the value as a string.
    Sample: to_text(7) -> "7"
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def type_name(value):
    """Return the name of the type of a value.

    Input: any value.
    Output: the type name as a string, such as "int" or "str".
    Sample: type_name(3.0) -> "float"
    """
    # Write your code here.
    pass


def is_truthy(value):
    """Return True if a value is truthy and False if it is falsy.

    Input: any value.
    Output: True or False.
    Sample: is_truthy("") -> False
    """
    # Write your code here.
    pass


def round_text(text, digits):
    """Convert a decimal string to a float and round it.

    Input: a string such as "3.14159" and the number of digits to keep.
    Output: the rounded float.
    Sample: round_text("3.14159", 2) -> 3.14
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def whole_number_text(text):
    """Turn a decimal string into the text of its whole-number part.

    Cut off the decimal part. Do not round.

    Input: a string such as "7.8".
    Output: a string such as "7".
    Sample: whole_number_text("7.8") -> "7"
    """
    # Write your code here.
    pass


def number_text_is_truthy(text):
    """Return True if the number inside a string is not zero.

    Careful: bool("0") is True, but this function must return False for "0".

    Input: a string that holds a number, such as "0", "0.0" or "5".
    Output: False if the number is zero, otherwise True.
    Sample: number_text_is_truthy("0.0") -> False
    """
    # Write your code here.
    pass
