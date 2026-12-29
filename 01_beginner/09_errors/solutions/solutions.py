"""Solutions for topic 09: Errors.

Try the exercises yourself before you read these.
"""


class InsufficientFundsError(Exception):
    """Raised when an account does not have enough money."""


# ---------- Easy ----------


def safe_divide(a, b):
    """Divide a by b, or return None if b is zero."""
    try:
        return a / b
    except ZeroDivisionError:
        return None


def to_int_or_default(text, default):
    """Convert text to an int, or return default."""
    try:
        return int(text)
    except ValueError:
        return default


def get_item(items, index):
    """Return the item at index, or None if it is out of range."""
    try:
        return items[index]
    except IndexError:
        return None


# ---------- Medium ----------


def check_age(age):
    """Check that an age is valid and return it."""
    # bool is a kind of int in Python, so rule it out first.
    if isinstance(age, bool) or not isinstance(age, int):
        raise TypeError(f"Age must be a whole number, not {age}")
    if age < 0 or age > 150:
        raise ValueError(f"Age must be between 0 and 150, not {age}")
    return age


def parse_key_value(text):
    """Split a "key=value" string into a (key, value) tuple."""
    if "=" not in text:
        raise ValueError(f"Missing '=' in {text}")
    # The second argument 1 means "split at the first = only".
    key, value = text.split("=", 1)
    key = key.strip()
    if not key:
        raise ValueError(f"Empty key in {text}")
    return key, value.strip()


def sum_valid_numbers(texts):
    """Add up the strings that hold whole numbers."""
    total = 0
    for text in texts:
        try:
            total += int(text)
        except ValueError:
            # Not a number: skip it on purpose.
            continue
    return total


# ---------- Hard ----------


def withdraw(balance, amount):
    """Take money out of an account and return the new balance."""
    if amount <= 0:
        raise ValueError(f"Amount must be positive, not {amount}")
    if amount > balance:
        raise InsufficientFundsError(f"Cannot take {amount} from {balance}")
    return balance - amount


def retry(func, attempts):
    """Call func until it works, up to a number of attempts."""
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    for attempt in range(attempts):
        try:
            return func()
        except Exception:
            # On the last attempt, re-raise the same exception.
            if attempt == attempts - 1:
                raise
