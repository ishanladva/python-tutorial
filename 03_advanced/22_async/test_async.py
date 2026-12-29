import asyncio
import inspect
import threading
import time

import pytest

from tools.loader import load

ex = load(__file__)


def run(coro):
    return asyncio.run(coro)


async def value_after(value, seconds):
    await asyncio.sleep(seconds)
    return value


# ---------- greet ----------


def test_greet():
    assert run(ex.greet("Ana")) == "Hello, Ana!"


def test_greet_is_coroutine_function():
    assert inspect.iscoroutinefunction(ex.greet)
    assert run(ex.greet("x")) == "Hello, x!"


def test_greet_waits():
    start = time.perf_counter()
    run(ex.greet("Ben", 0.2))
    assert time.perf_counter() - start >= 0.15


# ---------- run_all ----------


def test_run_all_order():
    coros = [value_after("a", 0.2), value_after("b", 0.0), value_after("c", 0.1)]
    assert run(ex.run_all(coros)) == ["a", "b", "c"]


def test_run_all_is_concurrent():
    start = time.perf_counter()
    assert run(ex.run_all([value_after(i, 0.2) for i in range(5)])) == list(range(5))
    assert time.perf_counter() - start < 0.6


def test_run_all_empty():
    assert run(ex.run_all([])) == []


# ---------- run_blocking ----------


def test_run_blocking_result():
    assert run(ex.run_blocking(sum, [1, 2, 3])) == 6


def test_run_blocking_does_not_block_loop():
    def blocking():
        time.sleep(0.3)
        return threading.get_ident()

    async def main():
        start = time.perf_counter()
        ident, _ = await asyncio.gather(
            ex.run_blocking(blocking), value_after(None, 0.3)
        )
        return ident, time.perf_counter() - start

    ident, elapsed = run(main())
    assert ident is not None
    assert ident != threading.get_ident()
    assert elapsed < 0.55


# ---------- with_timeout ----------


def test_with_timeout_in_time():
    assert run(ex.with_timeout(value_after(5, 0.01), 1)) == 5


def test_with_timeout_too_slow():
    cancelled = []

    async def slow():
        try:
            await asyncio.sleep(3)
        except asyncio.CancelledError:
            cancelled.append(True)
            raise

    start = time.perf_counter()
    assert run(ex.with_timeout(slow(), 0.1)) is None
    assert time.perf_counter() - start < 1
    assert cancelled == [True]


def test_with_timeout_passes_errors():
    async def boom():
        raise ValueError("boom")

    with pytest.raises(ValueError):
        run(ex.with_timeout(boom(), 1))


# ---------- limited_gather ----------


def test_limited_gather_limits_and_orders():
    state = {"running": 0, "most": 0}

    async def job(n):
        state["running"] += 1
        state["most"] = max(state["most"], state["running"])
        await asyncio.sleep(0.05)
        state["running"] -= 1
        return n * 10

    result = run(ex.limited_gather([job(n) for n in range(8)], 3))
    assert result == [n * 10 for n in range(8)]
    assert state["most"] == 3


def test_limited_gather_limit_one_is_sequential():
    start = time.perf_counter()
    run(ex.limited_gather([value_after(i, 0.1) for i in range(3)], 1))
    assert time.perf_counter() - start >= 0.28


# ---------- ticker ----------


def test_ticker_values():
    async def collect():
        return [i async for i in ex.ticker(4)]

    assert run(collect()) == [0, 1, 2, 3]


def test_ticker_is_async_generator():
    assert inspect.isasyncgenfunction(ex.ticker)

    async def collect():
        return [i async for i in ex.ticker(2)]

    assert run(collect()) == [0, 1]


def test_ticker_zero():
    async def collect():
        return [i async for i in ex.ticker(0, 0.1)]

    assert run(collect()) == []


def test_ticker_delay():
    async def collect():
        return [i async for i in ex.ticker(3, 0.1)]

    start = time.perf_counter()
    run(collect())
    assert time.perf_counter() - start >= 0.25


# ---------- worker_pool ----------


def test_worker_pool_order():
    async def double(n):
        await asyncio.sleep(0.01 * (5 - n))
        return n * 2

    assert run(ex.worker_pool([1, 2, 3, 4], double, workers=2)) == [2, 4, 6, 8]


def test_worker_pool_limits_workers():
    state = {"running": 0, "most": 0}

    async def job(n):
        state["running"] += 1
        state["most"] = max(state["most"], state["running"])
        await asyncio.sleep(0.02)
        state["running"] -= 1
        return n

    assert run(ex.worker_pool(range(10), job, workers=3)) == list(range(10))
    assert state["most"] == 3


def test_worker_pool_empty():
    async def job(n):
        return n

    assert run(ex.worker_pool([], job)) == []


def test_worker_pool_leaves_no_tasks():
    async def job(n):
        await asyncio.sleep(0)
        return n

    async def main():
        result = await ex.worker_pool(range(5), job, workers=2)
        current = asyncio.current_task()
        return result, [t for t in asyncio.all_tasks() if t is not current]

    assert run(main()) == (list(range(5)), [])


# ---------- race ----------


def test_race_returns_fastest_and_cancels_others():
    cancelled = []

    async def slow():
        try:
            await asyncio.sleep(5)
        except asyncio.CancelledError:
            cancelled.append(True)
            raise
        return "slow"

    start = time.perf_counter()
    assert run(ex.race([slow(), value_after("fast", 0.05)])) == "fast"
    assert time.perf_counter() - start < 1
    assert cancelled == [True]


def test_race_raises_first_error():
    async def boom():
        await asyncio.sleep(0.01)
        raise KeyError("first")

    with pytest.raises(KeyError):
        run(ex.race([value_after("slow", 2), boom()]))
