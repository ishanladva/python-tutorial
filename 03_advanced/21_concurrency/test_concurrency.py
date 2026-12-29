import math
import threading
import time

import pytest

from tools.loader import load

ex = load(__file__)


def slow(value, seconds):
    def func():
        time.sleep(seconds)
        return value

    return func


# ---------- run_in_thread ----------


def test_run_in_thread_result():
    assert ex.run_in_thread(pow, 2, 10) == 1024


def test_run_in_thread_uses_another_thread():
    main_id = threading.get_ident()
    ident = ex.run_in_thread(threading.get_ident)
    assert ident is not None
    assert ident != main_id


def test_run_in_thread_no_arguments():
    assert ex.run_in_thread(lambda: "done") == "done"


# ---------- parallel_map ----------


def test_parallel_map_order():
    assert ex.parallel_map(len, ["a", "bbb", "cc"]) == [1, 3, 2]


def test_parallel_map_empty():
    assert ex.parallel_map(len, []) == []


def test_parallel_map_is_concurrent():
    def wait_and_double(n):
        time.sleep(0.2)
        return n * 2

    start = time.perf_counter()
    assert ex.parallel_map(wait_and_double, range(5), workers=5) == [0, 2, 4, 6, 8]
    assert time.perf_counter() - start < 0.8


# ---------- SafeCounter ----------


def test_safe_counter_starts_at_zero():
    assert ex.SafeCounter().value == 0


def test_safe_counter_many_threads():
    counter = ex.SafeCounter()

    def work():
        for _ in range(10_000):
            counter.increment()

    threads = [threading.Thread(target=work) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert counter.value == 80_000


def test_safe_counter_amount_and_read_only():
    counter = ex.SafeCounter()
    counter.increment(5)
    assert counter.value == 5
    with pytest.raises(AttributeError):
        counter.value = 100


# ---------- run_all ----------


def test_run_all_results_and_errors():
    results = ex.run_all([lambda: 1, lambda: 1 / 0, lambda: "x"])
    assert results[0] == 1
    assert isinstance(results[1], ZeroDivisionError)
    assert results[2] == "x"


def test_run_all_keeps_order():
    funcs = [slow("first", 0.3), slow("second", 0.0), slow("third", 0.1)]
    assert ex.run_all(funcs) == ["first", "second", "third"]


def test_run_all_is_concurrent():
    start = time.perf_counter()
    assert ex.run_all([slow(i, 0.2) for i in range(4)], workers=4) == [0, 1, 2, 3]
    assert time.perf_counter() - start < 0.7


def test_run_all_empty():
    assert ex.run_all([]) == []


# ---------- first_completed ----------


def test_first_completed_returns_fastest():
    start = time.perf_counter()
    result = ex.first_completed([slow("slow", 1.5), slow("fast", 0.05)])
    elapsed = time.perf_counter() - start
    assert result == "fast"
    assert elapsed < 1.0


def test_first_completed_raises_error_of_first():
    def boom():
        raise ValueError("boom")

    with pytest.raises(ValueError):
        ex.first_completed([slow("slow", 1.0), boom])


# ---------- producer_consumer ----------


def test_producer_consumer():
    assert sorted(ex.producer_consumer([1, 2, 3], lambda n: n * 10)) == [10, 20, 30]


def test_producer_consumer_uses_several_threads():
    seen = set()
    lock = threading.Lock()

    def work(n):
        with lock:
            seen.add(threading.get_ident())
        time.sleep(0.05)
        return n

    results = ex.producer_consumer(range(12), work, workers=4)
    assert sorted(results) == list(range(12))
    assert len(seen) > 1
    assert threading.get_ident() not in seen


def test_producer_consumer_empty():
    assert ex.producer_consumer([], str) == []


def test_producer_consumer_threads_stop():
    before = threading.active_count()
    assert sorted(ex.producer_consumer(range(5), str, workers=3)) == list("01234")
    # "<=" because slow threads left over from earlier tests may finish now.
    assert threading.active_count() <= before


# ---------- cpu_parallel_map ----------


def test_cpu_parallel_map():
    assert ex.cpu_parallel_map(math.factorial, [5, 10, 0]) == [120, 3628800, 1]


def test_cpu_parallel_map_order_and_builtin():
    assert ex.cpu_parallel_map(abs, [-3, 2, -1], workers=2) == [3, 2, 1]


# ---------- run_with_timeout ----------


def test_run_with_timeout_result():
    assert ex.run_with_timeout(lambda: 42, 1.0) == 42


def test_run_with_timeout_too_slow():
    start = time.perf_counter()
    with pytest.raises(TimeoutError):
        ex.run_with_timeout(slow("late", 1.5), 0.1)
    assert time.perf_counter() - start < 1.0


def test_run_with_timeout_passes_errors_through():
    def boom():
        raise KeyError("missing")

    with pytest.raises(KeyError):
        ex.run_with_timeout(boom, 1.0)
