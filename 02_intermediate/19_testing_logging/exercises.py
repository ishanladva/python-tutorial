"""Exercises for topic 19: Testing and logging.

Replace each "pass" with your answer, then run:
    pytest 02_intermediate/19_testing_logging

Never use print() in these functions. Use the logger you are given.
"""

import logging
from collections.abc import Callable, Iterable
from typing import IO, Any

LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}

# ---------- Easy ----------


def get_logger(name: str, level: str = "INFO") -> logging.Logger:
    """Return the logger called name, with its level set to level.

    Sample: get_logger("app", "DEBUG").level -> logging.DEBUG
    """
    # Write your code here.
    pass


def parse_log_line(line: str) -> dict[str, str]:
    """Split a log line into its parts.

    The format is: "<date> <time> <LEVEL> <logger>: <message>".
    Raise ValueError if the line does not match, if LEVEL is not one of
    LEVELS, or if the logger name is empty.

    Sample: parse_log_line("2026-01-01 12:00:00 ERROR app.db: disk full")
        -> {"date": "2026-01-01", "time": "12:00:00", "level": "ERROR",
            "logger": "app.db", "message": "disk full"}
    """
    # Write your code here.
    pass


def count_levels(lines: Iterable[str]) -> dict[str, int]:
    """Count the log lines per level. Skip lines that cannot be parsed.

    Sample: count_levels([info_line, error_line, "garbage", info_line])
        -> {"INFO": 2, "ERROR": 1}
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def divide(a: float, b: float, logger: logging.Logger) -> float | None:
    """Divide a by b, logging what happens.

    Always log at DEBUG level: "dividing <a> by <b>".
    If b is 0, log at ERROR level: "division by zero" and return None.

    Sample: divide(1, 0, logger) -> None (and an ERROR record)
    """
    # Write your code here.
    pass


def process_orders(orders: Iterable[dict[str, Any]], logger: logging.Logger) -> int:
    """Add up the quantities of valid orders.

    Each order is a dict with "id" and "qty". A valid quantity is an int
    (not a bool) greater than 0. For each invalid order, log a WARNING:
        "skipping order <id>: invalid quantity <qty!r>"
    At the end, log INFO:
        "processed <number of valid orders> orders, total quantity <total>"

    Sample: process_orders([{"id": 1, "qty": 2}, {"id": 2, "qty": 0}], log) -> 2
    """
    # Write your code here.
    pass


def configure_logging(stream: IO[str], level: str = "INFO") -> logging.Logger:
    """Set up the logger called "app" to write to stream.

    - Remove every handler the "app" logger already has.
    - Add one StreamHandler(stream) with the format
      "%(levelname)s:%(name)s:%(message)s".
    - Set the logger's level, and set propagate to False.
    Calling it twice must not create duplicate output.

    Sample:
        log = configure_logging(buffer); log.info("hi")
        buffer.getvalue() -> "INFO:app:hi\\n"
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def retry_with_logging[T](
    func: Callable[[], T], attempts: int, logger: logging.Logger
) -> T:
    """Call func() up to `attempts` times, logging every failure.

    After each failed attempt, log a WARNING:
        "attempt <n> of <attempts> failed: <error>"
    If every attempt fails, log an ERROR: "all <attempts> attempts failed"
    and re-raise the last exception. Return the first successful result.

    Sample: retry_with_logging(flaky_function, 3, logger)
    """
    # Write your code here.
    pass


class ListHandler(logging.Handler):
    """A logging handler that stores formatted messages in a list.

    ListHandler(level=logging.NOTSET)
        .messages  a list of formatted strings, one per record (use
                   self.format(record) in emit()).

    Sample:
        handler = ListHandler(); logger.addHandler(handler)
        logger.warning("careful") -> handler.messages == ["careful"]
    """

    # Write your code here.
    pass
