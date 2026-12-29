# Solutions for topic 02: Basics.
# Try the exercises yourself before you read these.


# ---------- Easy ----------


def to_integer(text):
    # int() turns a string of digits into a whole number.
    return int(text)


def to_decimal(text):
    # float() turns a string into a decimal number.
    return float(text)


def to_text(value):
    # str() works with any value.
    return str(value)


# ---------- Medium ----------


def type_name(value):
    # type() gives the type. .__name__ gives its name as a string.
    return type(value).__name__


def is_truthy(value):
    # bool() returns False for falsy values (0, "", None, ...) and True
    # for everything else.
    return bool(value)


def round_text(text, digits):
    # Convert first, then round. round() needs a number, not a string.
    return round(float(text), digits)


# ---------- Hard ----------


def whole_number_text(text):
    # Three steps: string -> float -> int (cuts off decimals) -> string.
    # int(text) alone would fail for "7.8".
    return str(int(float(text)))


def number_text_is_truthy(text):
    # Convert to a number first. bool(0.0) is False, but bool("0") is True.
    return bool(float(text))
