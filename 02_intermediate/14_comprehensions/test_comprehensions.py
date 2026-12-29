import pytest

from tools.loader import load

ex = load(__file__)


@pytest.mark.parametrize(
    ("n", "expected"),
    [(4, [1, 4, 9, 16]), (1, [1]), (0, []), (6, [1, 4, 9, 16, 25, 36])],
)
def test_squares(n, expected):
    assert ex.squares(n) == expected


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [([1, 2, 3, 4], [2, 4]), ([], []), ([1, 3], []), ([0, -2, -3], [0, -2])],
)
def test_evens(numbers, expected):
    assert ex.evens(numbers) == expected


def test_evens_does_not_change_input():
    numbers = [1, 2, 3]
    assert ex.evens(numbers) == [2]
    assert numbers == [1, 2, 3]


@pytest.mark.parametrize(
    ("words", "expected"),
    [
        (["hi", "cat"], {"hi": 2, "cat": 3}),
        ([], {}),
        (["a", "a"], {"a": 1}),
        ([""], {"": 0}),
    ],
)
def test_word_lengths(words, expected):
    assert ex.word_lengths(words) == expected


@pytest.mark.parametrize(
    ("matrix", "expected"),
    [
        ([[1, 2], [3], []], [1, 2, 3]),
        ([], []),
        ([[]], []),
        ([["a"], ["b", "c"]], ["a", "b", "c"]),
    ],
)
def test_flatten(matrix, expected):
    assert ex.flatten(matrix) == expected


@pytest.mark.parametrize(
    ("mapping", "expected"),
    [({"a": 1, "b": 2}, {1: "a", 2: "b"}), ({}, {}), ({1: "one"}, {"one": 1})],
)
def test_invert(mapping, expected):
    assert ex.invert(mapping) == expected


@pytest.mark.parametrize(
    ("scores", "mark", "expected"),
    [
        ({"Ana": 70, "Ben": 40}, 50, {"Ana": "pass", "Ben": "fail"}),
        ({"Cleo": 50}, 50, {"Cleo": "pass"}),
        ({"Dan": 49.9}, 50, {"Dan": "fail"}),
        ({}, 50, {}),
    ],
)
def test_pass_or_fail(scores, mark, expected):
    assert ex.pass_or_fail(scores, mark) == expected


@pytest.mark.parametrize(
    ("matrix", "expected"),
    [
        ([[1, 2, 3], [4, 5, 6]], [[1, 4], [2, 5], [3, 6]]),
        ([[1]], [[1]]),
        ([[1, 2]], [[1], [2]]),
        ([], []),
    ],
)
def test_transpose(matrix, expected):
    assert ex.transpose(matrix) == expected


@pytest.mark.parametrize(
    ("limit", "expected"),
    [
        (4, []),
        (5, [(3, 4, 5)]),
        (13, [(3, 4, 5), (5, 12, 13), (6, 8, 10)]),
        (
            20,
            [
                (3, 4, 5),
                (5, 12, 13),
                (6, 8, 10),
                (8, 15, 17),
                (9, 12, 15),
                (12, 16, 20),
            ],
        ),
    ],
)
def test_pythagorean_triples(limit, expected):
    assert ex.pythagorean_triples(limit) == expected
