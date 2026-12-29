import pytest

from tools.loader import load

ex = load(__file__)


@pytest.mark.parametrize(
    ("a", "b", "expected"), [(2, 3, 5), (0, 0, 0), (-4, 4, 0), (1.5, 2.5, 4.0)]
)
def test_add(a, b, expected):
    assert ex.add(a, b) == expected


@pytest.mark.parametrize(
    ("width", "height", "expected"), [(4, 5, 20), (0, 5, 0), (2.5, 2, 5.0)]
)
def test_rectangle_area(width, height, expected):
    assert ex.rectangle_area(width, height) == expected


@pytest.mark.parametrize(
    ("n", "expected"), [(4, True), (7, False), (0, True), (-2, True), (-3, False)]
)
def test_is_even(n, expected):
    assert ex.is_even(n) is expected


@pytest.mark.parametrize(
    ("celsius", "expected"), [(100, 212.0), (0, 32.0), (-40, -40.0), (37, 98.6)]
)
def test_celsius_to_fahrenheit(celsius, expected):
    assert ex.celsius_to_fahrenheit(celsius) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("total", "expected"),
    [(125, "2h 5m"), (0, "0h 0m"), (59, "0h 59m"), (60, "1h 0m"), (1440, "24h 0m")],
)
def test_minutes_to_text(total, expected):
    assert ex.minutes_to_text(total) == expected


@pytest.mark.parametrize(
    ("value", "low", "high", "expected"),
    [
        (5, 1, 10, True),
        (1, 1, 10, True),
        (10, 1, 10, True),
        (0, 1, 10, False),
        (11, 1, 10, False),
        (-5, -10, 0, True),
    ],
)
def test_is_in_range(value, low, high, expected):
    assert ex.is_in_range(value, low, high) is expected


@pytest.mark.parametrize(
    ("year", "expected"),
    [(2024, True), (2023, False), (1900, False), (2000, True), (2100, False)],
)
def test_is_leap_year(year, expected):
    assert ex.is_leap_year(year) is expected


@pytest.mark.parametrize(
    ("items", "per_box", "expected"),
    [(10, 3, 4), (9, 3, 3), (0, 5, 0), (1, 5, 1), (5, 1, 5), (100, 100, 1)],
)
def test_boxes_needed(items, per_box, expected):
    assert ex.boxes_needed(items, per_box) == expected
