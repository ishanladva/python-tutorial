import pytest

from tools.loader import load

ex = load(__file__)


@pytest.mark.parametrize(
    ("text", "expected"),
    [("hello", "HELLO!"), ("", "!"), ("Hi There", "HI THERE!"), ("123", "123!")],
)
def test_shout(text, expected):
    assert ex.shout(text) == expected


@pytest.mark.parametrize(
    ("first", "last", "expected"),
    [("jane", "doe", "J.D."), ("Ana", "Lee", "A.L."), ("x", "y", "X.Y.")],
)
def test_initials(first, last, expected):
    assert ex.initials(first, last) == expected


@pytest.mark.parametrize(
    ("text", "expected"), [("Python", "n"), ("a", "a"), ("", ""), ("hi!", "!")]
)
def test_last_char(text, expected):
    assert ex.last_char(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("the quick brown fox", 4),
        ("  the quick  brown fox ", 4),
        ("hello", 1),
        ("", 0),
        ("     ", 0),
    ],
)
def test_count_words(text, expected):
    assert ex.count_words(text) == expected


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        ("1234567812345678", "************5678"),
        ("12345", "*2345"),
        ("1234", "1234"),
        ("12", "12"),
        ("", ""),
    ],
)
def test_mask_card(number, expected):
    assert ex.mask_card(number) == expected


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        (1234.5, "$1,234.50"),
        (0, "$0.00"),
        (5, "$5.00"),
        (999.999, "$1,000.00"),
        (1234567.891, "$1,234,567.89"),
    ],
)
def test_format_price(amount, expected):
    assert ex.format_price(amount) == expected


@pytest.mark.parametrize(
    "text",
    ["racecar", "A man, a plan, a canal: Panama", "", "a", "No 'x' in Nixon", "12321"],
)
def test_is_palindrome_true(text):
    assert ex.is_palindrome(text) is True


@pytest.mark.parametrize("text", ["hello", "ab", "race a car", "12 3"])
def test_is_palindrome_false(text):
    assert ex.is_palindrome(text) is False


@pytest.mark.parametrize(
    ("text", "shift", "expected"),
    [
        ("Hello, World!", 3, "Khoor, Zruog!"),
        ("abc", 1, "bcd"),
        ("xyz", 3, "abc"),
        ("XYZ", 3, "ABC"),
        ("abc", -1, "zab"),
        ("abc", 26, "abc"),
        ("abc", 0, "abc"),
        ("123 !?", 5, "123 !?"),
        ("", 4, ""),
    ],
)
def test_caesar_shift(text, shift, expected):
    assert ex.caesar_shift(text, shift) == expected


def test_caesar_shift_round_trip():
    secret = ex.caesar_shift("Attack at dawn!", 7)
    assert ex.caesar_shift(secret, -7) == "Attack at dawn!"
