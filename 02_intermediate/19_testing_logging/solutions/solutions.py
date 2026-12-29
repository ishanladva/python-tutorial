"""Solutions for topic 19: Testing and logging.

Try the exercises yourself before you read these.
"""

import logging
from collections.abc import Callable, Iterable
from typing import IO, Any, TypeGuard

LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}

# ---------- Easy ----------


def get_logger(name: str, level: str = "INFO") -> logging.Logger:
    """Return the logger called name, with its level set to level."""
    logger = logging.getLogger(name)
    logger.setLevel(level)  # setLevel accepts names such as "DEBUG"
    return logger


def parse_log_line(line: str) -> dict[str, str]:
    """Split a log line into its parts."""
    parts = line.strip().split(" ", 3)
    if len(parts) != 4:
        raise ValueError(f"Not a log line: {line!r}")
    date, time, level, rest = parts
    logger, separator, message = rest.partition(": ")
    if level not in LEVELS or not separator or not logger:
        raise ValueError(f"Not a log line: {line!r}")
    return {
        "date": date,
        "time": time,
        "level": level,
        "logger": logger,
        "message": message,
    }


def count_levels(lines: Iterable[str]) -> dict[str, int]:
    """Count the log lines per level, skipping bad lines."""
    counts: dict[str, int] = {}
    for line in lines:
        try:
            level = parse_log_line(line)["level"]
        except ValueError:
            continue
        counts[level] = counts.get(level, 0) + 1
    return counts


# ---------- Medium ----------


def divide(a: float, b: float, logger: logging.Logger) -> float | None:
    """Divide a by b, logging what happens."""
    logger.debug("dividing %s by %s", a, b)
    if b == 0:
        logger.error("division by zero")
        return None
    return a / b


def is_valid_quantity(qty: object) -> TypeGuard[int]:
    """Return True for whole numbers above 0 (bool does not count).

    TypeGuard[int] tells the type checker that qty is an int when this
    returns True.
    """
    return isinstance(qty, int) and not isinstance(qty, bool) and qty > 0


def process_orders(orders: Iterable[dict[str, Any]], logger: logging.Logger) -> int:
    """Add up the quantities of valid orders."""
    total = 0
    valid = 0
    for order in orders:
        qty = order.get("qty")
        if not is_valid_quantity(qty):
            logger.warning(
                "skipping order %s: invalid quantity %r", order.get("id"), qty
            )
            continue
        total += qty
        valid += 1
    logger.info("processed %d orders, total quantity %d", valid, total)
    return total


def configure_logging(stream: IO[str], level: str = "INFO") -> logging.Logger:
    """Set up the logger called "app" to write to stream."""
    logger = logging.getLogger("app")
    # Remove old handlers first, so repeated calls do not duplicate output.
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(levelname)s:%(name)s:%(message)s"))
    logger.addHandler(handler)
    logger.setLevel(level)
    logger.propagate = False
    return logger


# ---------- Hard ----------


def retry_with_logging[T](
    func: Callable[[], T], attempts: int, logger: logging.Logger
) -> T:
    """Call func() up to `attempts` times, logging every failure."""
    for attempt in range(1, attempts + 1):
        try:
            return func()
        except Exception as error:
            logger.warning("attempt %d of %d failed: %s", attempt, attempts, error)
            if attempt == attempts:
                logger.error("all %d attempts failed", attempts)
                raise
    raise ValueError("attempts must be at least 1")


class ListHandler(logging.Handler):
    """A logging handler that stores formatted messages in a list."""

    def __init__(self, level: int | str = logging.NOTSET) -> None:
        super().__init__(level)
        self.messages: list[str] = []

    def emit(self, record: logging.LogRecord) -> None:
        # self.format() uses the handler's formatter, or a plain default.
        self.messages.append(self.format(record))
