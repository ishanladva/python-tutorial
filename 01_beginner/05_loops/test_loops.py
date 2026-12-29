import pytest

from tools.loader import load

ex = load(__file__)


@pytest.mark.parametrize(
    ("n", "expected"), [(0, 0), (1, 1), (4, 10), (10, 55), (100, 5050)]
)
def test_sum_to(n, expected):
    assert ex.sum_to(n) == expected


@pytest.mark.parametrize(
    ("n", "expected"), [(0, 1), (1, 1), (2, 2), (5, 120), (10, 3628800)]
)
def test_factorial(n, expected):
    assert ex.factorial(n) == expected


@pytest.mark.parametrize(
    ("text", "char", "expected"),
    [
        ("banana", "a", 3),
        ("banana", "z", 0),
        ("", "a", 0),
        ("Aardvark", "a", 2),
        ("aaa", "a", 3),
        ("a b c", " ", 2),
    ],
)
def test_count_char(text, char, expected):
    assert ex.count_char(text, char) == expected


@pytest.mark.parametrize(
    ("n", "expected"), [(0, 0), (7, 7), (1234, 10), (1000, 1), (99999, 45)]
)
def test_sum_of_digits(n, expected):
    assert ex.sum_of_digits(n) == expected


@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97, 7919])
def test_is_prime_true(n):
    assert ex.is_prime(n) is True


@pytest.mark.parametrize("n", [-7, 0, 1, 4, 9, 15, 25, 100, 7917])
def test_is_prime_false(n):
    assert ex.is_prime(n) is False


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("hello", "olleh"),
        ("", ""),
        ("a", "a"),
        ("ab cd", "dc ba"),
        ("racecar", "racecar"),
    ],
)
def test_reverse_text(text, expected):
    assert ex.reverse_text(text) == expected


@pytest.mark.parametrize(
    ("n", "expected"), [(1, 0), (2, 1), (6, 8), (7, 16), (27, 111)]
)
def test_collatz_steps(n, expected):
    assert ex.collatz_steps(n) == expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [(0, 0), (1, 0), (2, 0), (3, 1), (10, 4), (11, 4), (12, 5), (100, 25)],
)
def test_count_primes_below(n, expected):
    assert ex.count_primes_below(n) == expected
