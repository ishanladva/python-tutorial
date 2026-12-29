import time
from types import SimpleNamespace

import pytest

from tools.loader import load

ex = load(__file__)


# ---------- uppercase_result ----------


def test_uppercase_result():
    @ex.uppercase_result
    def hi(name):
        return f"hi {name}"

    assert hi("ana") == "HI ANA"


def test_uppercase_result_keeps_metadata():
    @ex.uppercase_result
    def hi():
        """Say hi."""
        return "hi"

    assert hi.__name__ == "hi"
    assert hi.__doc__ == "Say hi."


def test_uppercase_result_keyword_arguments():
    @ex.uppercase_result
    def join(a, b="x"):
        return a + b

    assert join("a", b="b") == "AB"


# ---------- count_calls ----------


def test_count_calls():
    @ex.count_calls
    def ping(x=None):
        """Ping."""
        return "pong"

    assert ping.calls == 0
    assert ping() == "pong"
    ping(x=1)
    assert ping.calls == 2
    assert ping.__name__ == "ping"
    assert ping.__doc__ == "Ping."


def test_count_calls_counts_each_function_separately():
    @ex.count_calls
    def a():
        return 1

    @ex.count_calls
    def b():
        return 2

    a()
    a()
    b()
    assert (a.calls, b.calls) == (2, 1)


# ---------- Timer ----------


def test_timer_measures_time():
    with ex.Timer() as timer:
        time.sleep(0.05)
    assert 0.04 <= timer.elapsed < 1


def test_timer_returns_itself():
    timer = ex.Timer()
    with timer as value:
        pass
    assert value is timer
    assert isinstance(timer.elapsed, float)


def test_timer_does_not_hide_exceptions():
    timer = ex.Timer()
    with pytest.raises(ValueError):
        with timer:
            raise ValueError("boom")
    assert timer.elapsed >= 0


# ---------- repeat ----------


def test_repeat():
    @ex.repeat(3)
    def one():
        return 1

    assert one() == [1, 1, 1]


def test_repeat_passes_arguments_and_keeps_name():
    calls = []

    @ex.repeat(2)
    def record(value, extra=""):
        calls.append(value + extra)
        return len(calls)

    assert record("a", extra="!") == [1, 2]
    assert calls == ["a!", "a!"]
    assert record.__name__ == "record"


def test_repeat_zero():
    @ex.repeat(0)
    def one():
        return 1

    assert one() == []


# ---------- retry ----------


def make_flaky(failures, error=ConnectionError):
    state = {"calls": 0}

    def func(value=1):
        state["calls"] += 1
        if state["calls"] <= failures:
            raise error("failed")
        return value * 10

    return func, state


def test_retry_succeeds_after_failures():
    func, state = make_flaky(2)
    wrapped = ex.retry(3)(func)
    assert wrapped(value=4) == 40
    assert state["calls"] == 3


def test_retry_gives_up():
    func, state = make_flaky(5)
    wrapped = ex.retry(3, exceptions=(ConnectionError,))(func)
    with pytest.raises(ConnectionError):
        wrapped()
    assert state["calls"] == 3


def test_retry_does_not_retry_other_exceptions():
    func, state = make_flaky(5, error=KeyError)
    wrapped = ex.retry(3, exceptions=(ConnectionError,))(func)
    with pytest.raises(KeyError):
        wrapped()
    assert state["calls"] == 1


def test_retry_keeps_name():
    @ex.retry(2)
    def fetch():
        return "ok"

    assert fetch() == "ok"
    assert fetch.__name__ == "fetch"


# ---------- temporary_attribute ----------


def test_temporary_attribute_restores_value():
    settings = SimpleNamespace(debug=False)
    with ex.temporary_attribute(settings, "debug", True) as obj:
        assert obj is settings
        assert settings.debug is True
    assert settings.debug is False


def test_temporary_attribute_removes_new_attribute():
    settings = SimpleNamespace()
    with ex.temporary_attribute(settings, "level", 3):
        assert settings.level == 3
    assert not hasattr(settings, "level")


def test_temporary_attribute_restores_on_error():
    settings = SimpleNamespace(debug=False)
    with pytest.raises(RuntimeError):
        with ex.temporary_attribute(settings, "debug", True):
            raise RuntimeError("boom")
    assert settings.debug is False


def test_temporary_attribute_old_value_none():
    settings = SimpleNamespace(user=None)
    with ex.temporary_attribute(settings, "user", "ana"):
        pass
    assert settings.user is None


# ---------- memoize ----------


def test_memoize_runs_once_per_argument():
    calls = []

    @ex.memoize
    def square(n):
        """Square n."""
        calls.append(n)
        return n * n

    assert square(4) == 16
    assert square(4) == 16
    assert square(5) == 25
    assert calls == [4, 5]
    assert square.__name__ == "square"
    assert len(square.cache) == 2


def test_memoize_keyword_arguments():
    calls = []

    @ex.memoize
    def power(base, exp=2):
        calls.append((base, exp))
        return base**exp

    assert power(2, exp=3) == 8
    assert power(2, exp=3) == 8
    assert power(2) == 4
    assert calls == [(2, 3), (2, 2)]


def test_memoize_cache_clear():
    calls = []

    @ex.memoize
    def double(n):
        calls.append(n)
        return n * 2

    double(1)
    double.cache_clear()
    assert double.cache == {}
    double(1)
    assert calls == [1, 1]


def test_memoize_caches_none():
    calls = []

    @ex.memoize
    def nothing(x):
        calls.append(x)

    nothing(1)
    nothing(1)
    assert calls == [1]


def test_memoize_recursive_is_fast():
    @ex.memoize
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    assert fib(80) == 23416728348467685


# ---------- Transaction ----------


def test_transaction_commits():
    accounts = {"ana": 10, "ben": 5}
    with ex.Transaction(accounts) as tx:
        tx["ana"] -= 5
        tx["ben"] += 5
        tx["cleo"] = 1
    assert accounts == {"ana": 5, "ben": 10, "cleo": 1}


def test_transaction_rolls_back():
    accounts = {"ana": 10}
    with pytest.raises(ValueError):
        with ex.Transaction(accounts) as tx:
            tx["ana"] = 0
            raise ValueError("abort")
    assert accounts == {"ana": 10}


def test_transaction_works_on_a_copy():
    accounts = {"ana": 10}
    with ex.Transaction(accounts) as tx:
        assert tx is not accounts
        tx["ana"] = 1
        assert accounts["ana"] == 10
    assert accounts["ana"] == 1


def test_transaction_deletions_are_committed():
    data = {"a": 1, "b": 2}
    original = data
    with ex.Transaction(data) as tx:
        del tx["a"]
    assert data == {"b": 2}
    assert data is original
