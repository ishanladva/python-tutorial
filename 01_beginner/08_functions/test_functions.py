import pytest

from tools.loader import load

ex = load(__file__)


def add_one(x):
    return x + 1


def double(x):
    return x * 2


@pytest.mark.parametrize(("n", "expected"), [(4, 16), (0, 0), (-3, 9), (1.5, 2.25)])
def test_square(n, expected):
    assert ex.square(n) == expected


def test_greet_default():
    assert ex.greet("Ana") == "Hello, Ana!"


def test_greet_custom():
    assert ex.greet("Ana", "Welcome") == "Welcome, Ana!"


def test_greet_keyword_arguments():
    assert ex.greet(greeting="Hi", name="Ben") == "Hi, Ben!"


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [([3, 1, 4], (1, 4)), ([7], (7, 7)), ([-2, -9, 0], (-9, 0)), ([5, 5], (5, 5))],
)
def test_min_max(numbers, expected):
    assert ex.min_max(numbers) == expected


def test_min_max_returns_tuple():
    assert isinstance(ex.min_max([1, 2]), tuple)


def test_average():
    assert ex.average(1, 2, 3, 4) == pytest.approx(2.5)


def test_average_single():
    assert ex.average(7) == pytest.approx(7)


def test_average_negative():
    assert ex.average(-1, 1) == pytest.approx(0)


def test_average_no_numbers():
    assert ex.average() is None


def test_average_unpacked_list():
    assert ex.average(*[2, 4]) == pytest.approx(3)


def test_build_profile():
    assert ex.build_profile("Ana", age=30, city="Rome") == {
        "name": "Ana",
        "age": 30,
        "city": "Rome",
    }


def test_build_profile_name_only():
    assert ex.build_profile("Ben") == {"name": "Ben"}


@pytest.mark.parametrize(
    ("func", "value", "expected"),
    [(add_one, 3, 5), (double, 3, 12), (str.upper, "hi", "HI"), (abs, -4, 4)],
)
def test_apply_twice(func, value, expected):
    assert ex.apply_twice(func, value) == expected


def test_apply_twice_with_square():
    assert ex.apply_twice(ex.square, 3) == 81


def test_make_counter_counts_up():
    counter = ex.make_counter()
    assert counter() == 1
    assert counter() == 2
    assert counter() == 3


def test_make_counter_counters_are_independent():
    first = ex.make_counter()
    second = ex.make_counter()
    first()
    first()
    assert second() == 1
    assert first() == 3


def test_compose_order():
    add_one_then_double = ex.compose(double, add_one)
    assert add_one_then_double(2) == 6


def test_compose_other_order():
    double_then_add_one = ex.compose(add_one, double)
    assert double_then_add_one(2) == 5


def test_compose_returns_function():
    assert callable(ex.compose(add_one, add_one))


def test_compose_with_builtins():
    length_as_text = ex.compose(str, len)
    assert length_as_text("hello") == "5"
