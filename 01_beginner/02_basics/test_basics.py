import pytest

from tools.loader import load

ex = load(__file__)


@pytest.mark.parametrize(
    ("text", "expected"), [("42", 42), ("0", 0), ("-7", -7), (" 12 ", 12)]
)
def test_to_integer(text, expected):
    result = ex.to_integer(text)
    assert result == expected
    assert type(result) is int


@pytest.mark.parametrize(
    ("text", "expected"), [("3.5", 3.5), ("0.0", 0.0), ("-2.25", -2.25), ("4", 4.0)]
)
def test_to_decimal(text, expected):
    result = ex.to_decimal(text)
    assert result == expected
    assert type(result) is float


@pytest.mark.parametrize(
    ("value", "expected"),
    [(7, "7"), (3.5, "3.5"), (True, "True"), (None, "None"), ("hi", "hi")],
)
def test_to_text(value, expected):
    assert ex.to_text(value) == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (1, "int"),
        (3.0, "float"),
        ("3", "str"),
        (False, "bool"),
        (None, "NoneType"),
    ],
)
def test_type_name(value, expected):
    assert ex.type_name(value) == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, False),
        (0.0, False),
        ("", False),
        (None, False),
        (False, False),
        (1, True),
        (-1, True),
        ("0", True),
        ("False", True),
        (" ", True),
    ],
)
def test_is_truthy(value, expected):
    assert ex.is_truthy(value) is expected


@pytest.mark.parametrize(
    ("text", "digits", "expected"),
    [("3.14159", 2, 3.14), ("2.71828", 3, 2.718), ("10", 1, 10.0), ("-1.26", 1, -1.3)],
)
def test_round_text(text, digits, expected):
    assert ex.round_text(text, digits) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("text", "expected"),
    [("7.8", "7"), ("7.2", "7"), ("0.99", "0"), ("-2.5", "-2"), ("5", "5")],
)
def test_whole_number_text(text, expected):
    assert ex.whole_number_text(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("0", False),
        ("0.0", False),
        ("-0", False),
        ("5", True),
        ("-1", True),
        ("0.01", True),
        (" 3 ", True),
    ],
)
def test_number_text_is_truthy(text, expected):
    assert ex.number_text_is_truthy(text) is expected
