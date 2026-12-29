import io
import logging
import uuid

import pytest

from tools.loader import load

ex = load(__file__)

INFO_LINE = "2026-01-01 12:00:00 INFO app: started"
ERROR_LINE = "2026-01-01 12:00:05 ERROR app.db: disk full"


@pytest.fixture
def logger() -> logging.Logger:
    """A fresh logger with a unique name for every test."""
    log = logging.getLogger(f"test.{uuid.uuid4().hex}")
    log.setLevel(logging.DEBUG)
    return log


def messages(caplog: pytest.LogCaptureFixture, level: int) -> list[str]:
    return [r.getMessage() for r in caplog.records if r.levelno == level]


# ---------- get_logger ----------


def test_get_logger_default_level():
    log = ex.get_logger("exercise.default")
    assert log is logging.getLogger("exercise.default")
    assert log.level == logging.INFO


def test_get_logger_custom_level():
    assert ex.get_logger("exercise.debug", "DEBUG").level == logging.DEBUG


# ---------- parse_log_line ----------


def test_parse_log_line():
    assert ex.parse_log_line(ERROR_LINE) == {
        "date": "2026-01-01",
        "time": "12:00:05",
        "level": "ERROR",
        "logger": "app.db",
        "message": "disk full",
    }


def test_parse_log_line_message_with_colon():
    line = "2026-01-01 12:00:00 WARNING web: retry: 3 left"
    assert ex.parse_log_line(line)["message"] == "retry: 3 left"


def test_parse_log_line_strips_new_line():
    assert ex.parse_log_line(INFO_LINE + "\n")["message"] == "started"


@pytest.mark.parametrize(
    "line",
    [
        "",
        "garbage",
        "2026-01-01 12:00:00 LOUD app: x",
        "2026-01-01 12:00:00 INFO app no colon",
        "2026-01-01 12:00:00 INFO : empty logger",
    ],
)
def test_parse_log_line_invalid(line):
    with pytest.raises(ValueError):
        ex.parse_log_line(line)


# ---------- count_levels ----------


def test_count_levels():
    lines = [INFO_LINE, ERROR_LINE, "garbage", INFO_LINE]
    assert ex.count_levels(lines) == {"INFO": 2, "ERROR": 1}


def test_count_levels_empty():
    assert ex.count_levels([]) == {}


# ---------- divide ----------


def test_divide(logger, caplog):
    with caplog.at_level(logging.DEBUG, logger=logger.name):
        assert ex.divide(10, 4, logger) == 2.5
    assert messages(caplog, logging.DEBUG) == ["dividing 10 by 4"]
    assert messages(caplog, logging.ERROR) == []


def test_divide_by_zero(logger, caplog):
    with caplog.at_level(logging.DEBUG, logger=logger.name):
        assert ex.divide(1, 0, logger) is None
    assert messages(caplog, logging.DEBUG) == ["dividing 1 by 0"]
    assert messages(caplog, logging.ERROR) == ["division by zero"]


# ---------- process_orders ----------


def test_process_orders(logger, caplog):
    orders = [
        {"id": 1, "qty": 2},
        {"id": 2, "qty": 0},
        {"id": 3, "qty": "5"},
        {"id": 4, "qty": 3},
        {"id": 5, "qty": True},
        {"id": 6},
    ]
    with caplog.at_level(logging.DEBUG, logger=logger.name):
        assert ex.process_orders(orders, logger) == 5
    assert messages(caplog, logging.WARNING) == [
        "skipping order 2: invalid quantity 0",
        "skipping order 3: invalid quantity '5'",
        "skipping order 5: invalid quantity True",
        "skipping order 6: invalid quantity None",
    ]
    assert messages(caplog, logging.INFO) == ["processed 2 orders, total quantity 5"]


def test_process_orders_empty(logger, caplog):
    with caplog.at_level(logging.DEBUG, logger=logger.name):
        assert ex.process_orders([], logger) == 0
    assert messages(caplog, logging.INFO) == ["processed 0 orders, total quantity 0"]


# ---------- configure_logging ----------


def test_configure_logging_format():
    buffer = io.StringIO()
    log = ex.configure_logging(buffer)
    log.info("hi")
    log.debug("hidden")
    assert log.name == "app"
    assert buffer.getvalue() == "INFO:app:hi\n"
    assert log.propagate is False


def test_configure_logging_twice_no_duplicates():
    first = io.StringIO()
    second = io.StringIO()
    ex.configure_logging(first)
    log = ex.configure_logging(second, "DEBUG")
    log.debug("once")
    assert first.getvalue() == ""
    assert second.getvalue() == "DEBUG:app:once\n"
    assert len(log.handlers) == 1


# ---------- retry_with_logging ----------


def make_flaky(failures):
    state = {"calls": 0}

    def func():
        state["calls"] += 1
        if state["calls"] <= failures:
            raise ConnectionError(f"timeout {state['calls']}")
        return "ok"

    return func, state


def test_retry_with_logging_success(logger, caplog):
    func, state = make_flaky(2)
    with caplog.at_level(logging.DEBUG, logger=logger.name):
        assert ex.retry_with_logging(func, 3, logger) == "ok"
    assert state["calls"] == 3
    assert messages(caplog, logging.WARNING) == [
        "attempt 1 of 3 failed: timeout 1",
        "attempt 2 of 3 failed: timeout 2",
    ]
    assert messages(caplog, logging.ERROR) == []


def test_retry_with_logging_failure(logger, caplog):
    func, state = make_flaky(10)
    with caplog.at_level(logging.DEBUG, logger=logger.name):
        with pytest.raises(ConnectionError, match="timeout 2"):
            ex.retry_with_logging(func, 2, logger)
    assert state["calls"] == 2
    assert messages(caplog, logging.ERROR) == ["all 2 attempts failed"]


# ---------- ListHandler ----------


def test_list_handler_collects_messages(logger):
    handler = ex.ListHandler()
    logger.addHandler(handler)
    logger.warning("careful")
    logger.info("value %d", 42)
    assert handler.messages == ["careful", "value 42"]


def test_list_handler_uses_formatter(logger):
    handler = ex.ListHandler()
    handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
    logger.addHandler(handler)
    logger.error("boom")
    assert handler.messages == ["ERROR boom"]


def test_list_handler_level(logger):
    handler = ex.ListHandler(logging.ERROR)
    logger.addHandler(handler)
    logger.warning("ignored")
    logger.error("kept")
    assert handler.messages == ["kept"]


def test_list_handlers_are_independent(logger):
    first = ex.ListHandler()
    second = ex.ListHandler()
    logger.addHandler(first)
    logger.info("x")
    assert second.messages == []
