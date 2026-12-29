import pytest

from tools.loader import load

ex = load(__file__)


def make_flaky(failures, result="ok"):
    """Return a function that fails `failures` times, then returns result."""
    calls = {"count": 0}

    def flaky():
        calls["count"] += 1
        if calls["count"] <= failures:
            raise ConnectionError(f"failure {calls['count']}")
        return result

    flaky.calls = calls
    return flaky


@pytest.mark.parametrize(
    ("a", "b", "expected"), [(10, 4, 2.5), (0, 5, 0), (-9, 3, -3), (1, 0, None)]
)
def test_safe_divide(a, b, expected):
    assert ex.safe_divide(a, b) == expected


def test_safe_divide_zero_is_none():
    assert ex.safe_divide(0, 0) is None


@pytest.mark.parametrize(
    ("text", "default", "expected"),
    [("42", 0, 42), ("-7", 0, -7), ("abc", 0, 0), ("", -1, -1), ("3.5", None, None)],
)
def test_to_int_or_default(text, default, expected):
    assert ex.to_int_or_default(text, default) == expected


@pytest.mark.parametrize(
    ("items", "index", "expected"),
    [([10, 20, 30], 0, 10), ([10, 20, 30], -1, 30), ([10, 20, 30], 5, None)],
)
def test_get_item(items, index, expected):
    assert ex.get_item(items, index) == expected


def test_get_item_empty_list():
    assert ex.get_item([], 0) is None


@pytest.mark.parametrize("age", [0, 30, 150])
def test_check_age_valid(age):
    assert ex.check_age(age) == age


@pytest.mark.parametrize("age", [-1, 151, -100])
def test_check_age_value_error(age):
    with pytest.raises(ValueError):
        ex.check_age(age)


@pytest.mark.parametrize("age", ["30", 30.5, None, True, False])
def test_check_age_type_error(age):
    with pytest.raises(TypeError):
        ex.check_age(age)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("name=Ana", ("name", "Ana")),
        (" name = Ana ", ("name", "Ana")),
        ("a=b=c", ("a", "b=c")),
        ("empty=", ("empty", "")),
    ],
)
def test_parse_key_value(text, expected):
    assert ex.parse_key_value(text) == expected


@pytest.mark.parametrize("text", ["no equals", "", "=value", "  = value"])
def test_parse_key_value_errors(text):
    with pytest.raises(ValueError):
        ex.parse_key_value(text)


@pytest.mark.parametrize(
    ("texts", "expected"),
    [
        (["1", "two", "3", ""], 4),
        ([], 0),
        (["x", "y"], 0),
        (["-5", "5", " 10 "], 10),
        (["1.5", "2"], 2),
    ],
)
def test_sum_valid_numbers(texts, expected):
    assert ex.sum_valid_numbers(texts) == expected


@pytest.mark.parametrize(
    ("balance", "amount", "expected"), [(100, 30, 70), (100, 100, 0), (50, 0.5, 49.5)]
)
def test_withdraw(balance, amount, expected):
    assert ex.withdraw(balance, amount) == expected


def test_withdraw_too_much():
    with pytest.raises(ex.InsufficientFundsError):
        ex.withdraw(100, 300)


@pytest.mark.parametrize("amount", [0, -10])
def test_withdraw_invalid_amount(amount):
    with pytest.raises(ValueError):
        ex.withdraw(100, amount)


def test_retry_success_first_time():
    func = make_flaky(0, "done")
    assert ex.retry(func, 3) == "done"
    assert func.calls["count"] == 1


def test_retry_success_after_failures():
    func = make_flaky(2, "done")
    assert ex.retry(func, 3) == "done"
    assert func.calls["count"] == 3


def test_retry_all_attempts_fail():
    func = make_flaky(5)
    with pytest.raises(ConnectionError, match="failure 3"):
        ex.retry(func, 3)
    assert func.calls["count"] == 3


def test_retry_invalid_attempts():
    with pytest.raises(ValueError):
        ex.retry(make_flaky(0), 0)


def test_retry_returns_falsy_result():
    assert ex.retry(make_flaky(1, 0), 2) == 0
