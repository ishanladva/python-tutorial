import pytest

from tools.loader import load

ex = load(__file__)


@pytest.mark.parametrize(
    ("words", "expected"),
    [
        (["ccc", "a", "bb"], ["a", "bb", "ccc"]),
        (["bb", "aa", "c"], ["c", "bb", "aa"]),
        ([], []),
        (["same", "size", "four"], ["same", "size", "four"]),
    ],
)
def test_sort_by_length(words, expected):
    assert ex.sort_by_length(words) == expected


def test_sort_by_length_does_not_change_input():
    words = ["ccc", "a"]
    assert ex.sort_by_length(words) == ["a", "ccc"]
    assert words == ["ccc", "a"]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [([3, -1, 0, 2], [3, 2]), ([], []), ([-1, 0], []), ([0.5, -0.5], [0.5])],
)
def test_only_positive(numbers, expected):
    assert ex.only_positive(numbers) == expected


def test_only_positive_returns_list():
    assert isinstance(ex.only_positive([1]), list)


@pytest.mark.parametrize(
    ("words", "expected"), [(["a", "Bc"], ["A", "BC"]), ([], []), (["ß"], ["SS"])]
)
def test_to_upper_all(words, expected):
    assert ex.to_upper_all(words) == expected


def test_to_upper_all_returns_list():
    assert isinstance(ex.to_upper_all(["a"]), list)


def test_sort_people():
    people = [
        {"name": "Cy", "age": 30},
        {"name": "Al", "age": 30},
        {"name": "Bo", "age": 25},
    ]
    result = ex.sort_people(people)
    assert [p["name"] for p in result] == ["Bo", "Al", "Cy"]
    assert people[0]["name"] == "Cy"


def test_sort_people_empty():
    assert ex.sort_people([]) == []


@pytest.mark.parametrize(
    ("numbers", "expected"), [([2, 3, 4], 24), ([], 1), ([5], 5), ([2, 0, 9], 0)]
)
def test_product(numbers, expected):
    assert ex.product(numbers) == expected


@pytest.mark.parametrize(
    ("exponent", "base", "expected"), [(3, 2, 8), (2, 5, 25), (0, 7, 1), (1, -4, -4)]
)
def test_power_of(exponent, base, expected):
    assert ex.power_of(exponent)(base) == expected


def test_power_of_functions_are_independent():
    square = ex.power_of(2)
    cube = ex.power_of(3)
    assert square(3) == 9
    assert cube(3) == 27


def test_pipeline_left_to_right():
    assert ex.pipeline(str.strip, str.upper)("  hi ") == "HI"


def test_pipeline_order_matters():
    def add_one(x):
        return x + 1

    def double(x):
        return x * 2

    assert ex.pipeline(add_one, double)(3) == 8
    assert ex.pipeline(double, add_one)(3) == 7


def test_pipeline_empty_returns_input():
    assert ex.pipeline()(42) == 42


def test_pipeline_single_function():
    assert ex.pipeline(len)("hello") == 5


def test_count_by():
    assert ex.count_by(["apple", "avocado", "banana"], lambda w: w[0]) == {
        "a": 2,
        "b": 1,
    }


def test_count_by_order_of_first_appearance():
    result = ex.count_by([3, 1, 4, 1, 5, 9, 2, 6], lambda n: n % 2 == 0)
    assert result == {False: 5, True: 3}
    assert list(result) == [False, True]


def test_count_by_empty():
    assert ex.count_by([], len) == {}


def test_count_by_works_with_iterators():
    assert ex.count_by(iter(["a", "bb", "cc"]), len) == {1: 1, 2: 2}
