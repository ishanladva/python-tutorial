import math
import os.path
import random
from datetime import date

import pytest

from tools.loader import load

ex = load(__file__)


@pytest.mark.parametrize(
    ("radius", "expected"), [(1, math.pi), (0, 0), (2, 4 * math.pi), (0.5, math.pi / 4)]
)
def test_circle_area(radius, expected):
    assert ex.circle_area(radius) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("a", "b", "expected"), [(3, 4, 5.0), (5, 12, 13.0), (0, 7, 7.0), (1, 1, 2**0.5)]
)
def test_hypotenuse(a, b, expected):
    assert ex.hypotenuse(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("start", "end", "expected"),
    [
        (date(2026, 12, 29), date(2027, 1, 1), 3),
        (date(2026, 1, 1), date(2026, 1, 1), 0),
        (date(2024, 2, 28), date(2024, 3, 1), 2),
        (date(2027, 1, 1), date(2026, 12, 29), -3),
    ],
)
def test_days_between(start, end, expected):
    assert ex.days_between(start, end) == expected


@pytest.mark.parametrize(
    ("text", "n", "expected"),
    [
        ("a b a c b a", 2, [("a", 3), ("b", 2)]),
        ("The the THE cat", 1, [("the", 3)]),
        ("x y z", 2, [("x", 1), ("y", 1)]),
        ("", 3, []),
        ("one", 5, [("one", 1)]),
    ],
)
def test_most_common_words(text, n, expected):
    assert ex.most_common_words(text, n) == expected


def test_group_by_first_letter():
    assert ex.group_by_first_letter(["apple", "Avocado", "banana"]) == {
        "a": ["apple", "Avocado"],
        "b": ["banana"],
    }


def test_group_by_first_letter_empty():
    assert ex.group_by_first_letter([]) == {}


def test_group_by_first_letter_returns_plain_dict():
    result = ex.group_by_first_letter(["x"])
    assert type(result) is dict


def test_roll_dice_length_and_range():
    rolls = ex.roll_dice(100, 1)
    assert len(rolls) == 100
    assert all(1 <= roll <= 6 for roll in rolls)


def test_roll_dice_is_repeatable():
    assert ex.roll_dice(10, 42) == ex.roll_dice(10, 42)


def test_roll_dice_matches_seeded_generator():
    rng = random.Random(7)
    assert ex.roll_dice(5, 7) == [rng.randint(1, 6) for _ in range(5)]


def test_roll_dice_zero():
    assert ex.roll_dice(0, 1) == []


@pytest.mark.parametrize(
    ("today", "birthday", "expected"),
    [
        (date(2026, 12, 29), date(1990, 1, 1), 3),
        (date(2026, 5, 10), date(2000, 5, 10), 0),
        (date(2026, 5, 11), date(2000, 5, 10), 364),
        (date(2027, 5, 11), date(2000, 5, 10), 365),
        (date(2026, 2, 1), date(2000, 2, 29), 28),
        (date(2028, 2, 1), date(2000, 2, 29), 28),
        (date(2026, 3, 1), date(2000, 2, 29), 0),
        (date(2027, 3, 2), date(2000, 2, 29), 364),
    ],
)
def test_days_until_birthday(today, birthday, expected):
    assert ex.days_until_birthday(today, birthday) == expected


def test_load_attribute_function():
    assert ex.load_attribute("math.sqrt")(16) == 4.0


def test_load_attribute_nested_module():
    assert ex.load_attribute("os.path.join") is os.path.join


def test_load_attribute_constant():
    assert ex.load_attribute("math.pi") == math.pi


def test_load_attribute_no_dot():
    with pytest.raises(ValueError):
        ex.load_attribute("math")


def test_load_attribute_missing_module():
    with pytest.raises(ImportError):
        ex.load_attribute("no_such_module_xyz.thing")


def test_load_attribute_missing_attribute():
    with pytest.raises(AttributeError):
        ex.load_attribute("math.no_such_function")
