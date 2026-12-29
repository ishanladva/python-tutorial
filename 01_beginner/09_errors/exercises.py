"""Exercises for topic 09: Errors.

Replace each "pass" with your answer, then run:
    pytest 01_beginner/09_errors
"""


class InsufficientFundsError(Exception):
    """Raised when an account does not have enough money.

    This class is already complete. Use it in withdraw() below.
    """


# ---------- Easy ----------


def safe_divide(a, b):
    """Divide a by b. Use try/except, not an if check.

    Input: two numbers.
    Output: a / b, or None if b is zero.
    Sample: safe_divide(10, 4) -> 2.5, safe_divide(1, 0) -> None
    """
    # Write your code here.
    pass


def to_int_or_default(text, default):
    """Convert text to an int. Return default if that is not possible.

    Input: a string and a default value.
    Output: the int, or the default.
    Sample: to_int_or_default("42", 0) -> 42
            to_int_or_default("abc", 0) -> 0
    """
    # Write your code here.
    pass


def get_item(items, index):
    """Return the item at a position in a list. Use try/except.

    Input: a list and an index (which may be negative).
    Output: the item, or None if the index is out of range.
    Sample: get_item([10, 20, 30], 5) -> None
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def check_age(age):
    """Check that an age is valid and return it.

    Raise TypeError if age is not an int (True and False do not count as
    ints here). Raise ValueError if age is below 0 or above 150.

    Input: any value.
    Output: the same age, if it is valid.
    Sample: check_age(30) -> 30, check_age(-1) raises ValueError
    """
    # Write your code here.
    pass


def parse_key_value(text):
    """Split a "key=value" string into a tuple.

    Split at the first "=" only. Remove spaces around the key and the
    value. Raise ValueError if there is no "=" or if the key is empty.

    Input: a string.
    Output: a tuple (key, value).
    Sample: parse_key_value(" name = Ana ") -> ("name", "Ana")
            parse_key_value("a=b=c") -> ("a", "b=c")
    """
    # Write your code here.
    pass


def sum_valid_numbers(texts):
    """Add up the strings that hold whole numbers. Skip the others.

    Input: a list of strings.
    Output: the sum of all values that int() can convert.
    Sample: sum_valid_numbers(["1", "two", "3", ""]) -> 4
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def withdraw(balance, amount):
    """Take money out of an account and return the new balance.

    Raise ValueError if amount is 0 or less.
    Raise InsufficientFundsError if amount is more than balance.

    Input: the current balance and the amount to take out.
    Output: the new balance.
    Sample: withdraw(100, 30) -> 70
            withdraw(100, 300) raises InsufficientFundsError
    """
    # Write your code here.
    pass


def retry(func, attempts):
    """Call a function until it works, up to a number of attempts.

    Call func() with no arguments. If it raises an Exception, try again.
    Return the first result that does not raise. If every attempt fails,
    raise the exception from the last attempt.
    Raise ValueError if attempts is less than 1.

    Input: a function with no parameters and a whole number of attempts.
    Output: the result of the first successful call.
    Sample: if get_answer() returns 42, then retry(get_answer, 3) -> 42
    """
    # Write your code here.
    pass
