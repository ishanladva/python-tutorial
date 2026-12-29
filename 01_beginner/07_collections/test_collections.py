import pytest

from tools.loader import load

ex = load(__file__)


@pytest.mark.parametrize(
    ("items", "expected"),
    [(["a", "b", "c"], "b"), ([1, 2], 2), ([1], None), ([], None)],
)
def test_second_item(items, expected):
    assert ex.second_item(items) == expected


def test_second_item_can_be_falsy():
    assert ex.second_item([1, 0]) == 0


@pytest.mark.parametrize(
    ("items", "expected"),
    [([1, 2, 2, 3, 3, 3], 3), ([], 0), (["a"], 1), (["a", "A"], 2), ([0, 0, 0], 1)],
)
def test_unique_count(items, expected):
    assert ex.unique_count(items) == expected


def test_get_or_default_found():
    assert ex.get_or_default({"a": 1, "b": 2}, "b", 0) == 2


def test_get_or_default_missing():
    assert ex.get_or_default({"a": 1}, "z", "none") == "none"


def test_get_or_default_value_is_falsy():
    assert ex.get_or_default({"a": 0}, "a", 99) == 0


def test_get_or_default_does_not_change_input():
    data = {"a": 1}
    assert ex.get_or_default(data, "b", 2) == 2
    assert data == {"a": 1}


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("The cat the hat", {"the": 2, "cat": 1, "hat": 1}),
        ("", {}),
        ("one", {"one": 1}),
        ("  a  A a ", {"a": 3}),
    ],
)
def test_word_counts(text, expected):
    assert ex.word_counts(text) == expected


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ([3, 1, 2, 2], [2, 3, 4], [2, 3]),
        ([1, 2], [3, 4], []),
        ([], [1], []),
        (["b", "a"], ["a", "b", "c"], ["a", "b"]),
    ],
)
def test_common_items(first, second, expected):
    assert ex.common_items(first, second) == expected


def test_common_items_returns_list():
    assert isinstance(ex.common_items([1], [1]), list)


@pytest.mark.parametrize(
    ("data", "expected"),
    [({"a": 1, "b": 2}, {1: "a", 2: "b"}), ({}, {}), ({"x": "y"}, {"y": "x"})],
)
def test_invert_dict(data, expected):
    assert ex.invert_dict(data) == expected


def test_invert_dict_does_not_change_input():
    data = {"a": 1}
    assert ex.invert_dict(data) == {1: "a"}
    assert data == {"a": 1}


@pytest.mark.parametrize(
    ("words", "expected"),
    [
        (["hi", "cat", "yo", "dog"], {2: ["hi", "yo"], 3: ["cat", "dog"]}),
        ([], {}),
        (["a"], {1: ["a"]}),
        (["", "ab", ""], {0: ["", ""], 2: ["ab"]}),
    ],
)
def test_group_by_length(words, expected):
    assert ex.group_by_length(words) == expected


@pytest.mark.parametrize(
    ("matrix", "expected"),
    [
        ([[1, 2, 3], [4, 5, 6]], [[1, 4], [2, 5], [3, 6]]),
        ([[1, 2], [3, 4]], [[1, 3], [2, 4]]),
        ([[1, 2, 3]], [[1], [2], [3]]),
        ([[1], [2]], [[1, 2]]),
        ([], []),
    ],
)
def test_transpose(matrix, expected):
    assert ex.transpose(matrix) == expected


def test_transpose_does_not_change_input():
    matrix = [[1, 2], [3, 4]]
    assert ex.transpose(matrix) == [[1, 3], [2, 4]]
    assert matrix == [[1, 2], [3, 4]]
