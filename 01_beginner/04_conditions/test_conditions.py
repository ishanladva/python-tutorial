import pytest

from tools.loader import load

ex = load(__file__)


@pytest.mark.parametrize(
    ("n", "expected"),
    [(5, "positive"), (-3, "negative"), (0, "zero"), (0.1, "positive")],
)
def test_sign(n, expected):
    assert ex.sign(n) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"), [(3, 8, 8), (8, 3, 8), (4, 4, 4), (-1, -5, -1)]
)
def test_larger(a, b, expected):
    assert ex.larger(a, b) == expected


@pytest.mark.parametrize(
    ("age", "expected"),
    [(0, 5), (11, 5), (12, 10), (30, 10), (64, 10), (65, 7), (90, 7)],
)
def test_ticket_price(age, expected):
    assert ex.ticket_price(age) == expected


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (100, "A"),
        (90, "A"),
        (89, "B"),
        (80, "B"),
        (75, "C"),
        (60, "D"),
        (59, "F"),
        (0, "F"),
        (-1, "invalid"),
        (101, "invalid"),
    ],
)
def test_letter_grade(score, expected):
    assert ex.letter_grade(score) == expected


@pytest.mark.parametrize(
    ("day", "expected"),
    [
        ("Monday", "weekday"),
        ("Wednesday", "weekday"),
        ("Friday", "weekday"),
        ("Saturday", "weekend"),
        ("Sunday", "weekend"),
        ("Funday", "unknown"),
        ("", "unknown"),
    ],
)
def test_day_type(day, expected):
    assert ex.day_type(day) == expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, "1"),
        (3, "Fizz"),
        (5, "Buzz"),
        (15, "FizzBuzz"),
        (30, "FizzBuzz"),
        (9, "Fizz"),
        (10, "Buzz"),
        (7, "7"),
    ],
)
def test_fizzbuzz(n, expected):
    assert ex.fizzbuzz(n) == expected


@pytest.mark.parametrize(
    ("sides", "expected"),
    [
        ((3, 4, 5), "scalene"),
        ((2, 2, 2), "equilateral"),
        ((2, 2, 3), "isosceles"),
        ((3, 2, 2), "isosceles"),
        ((2, 3, 2), "isosceles"),
        ((1, 2, 3), "invalid"),
        ((1, 1, 5), "invalid"),
        ((0, 0, 0), "invalid"),
        ((-1, 2, 2), "invalid"),
    ],
)
def test_triangle_type(sides, expected):
    a, b, c = sides
    assert ex.triangle_type(a, b, c) == expected


@pytest.mark.parametrize(
    ("a", "operator", "b", "expected"),
    [
        (2, "+", 3, 5),
        (2, "-", 3, -1),
        (6, "*", 7, 42),
        (7, "/", 2, 3.5),
        (0, "/", 5, 0),
    ],
)
def test_calculate(a, operator, b, expected):
    assert ex.calculate(a, operator, b) == expected


@pytest.mark.parametrize(
    ("a", "operator", "b"), [(1, "/", 0), (1, "^", 2), (1, "", 2), (1, "plus", 2)]
)
def test_calculate_returns_none(a, operator, b):
    assert ex.calculate(a, operator, b) is None
