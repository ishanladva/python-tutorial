"""Examples for topic 19: Testing and logging.

Run this file with: python examples.py

The tests that go with these examples are in example_tests.py. Run them with:
    pytest 02_intermediate/19_testing_logging/example_tests.py
"""

import io
import logging
import sys

# ---------- A small module to test and log ----------

logger = logging.getLogger("shop")


def total(prices: list[float]) -> float:
    """Return the sum of prices, rounded to cents."""
    logger.debug("Adding %d prices", len(prices))
    return round(sum(prices), 2)


def apply_discount(price: float, percent: float) -> float:
    """Return the price after a percentage discount."""
    if not 0 <= percent <= 100:
        raise ValueError(f"Invalid discount: {percent}")
    if percent > 50:
        logger.warning("Large discount of %s%% on %s", percent, price)
    return round(price * (1 - percent / 100), 2)


# ---------- Configure logging once, at program start ----------

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)-8s %(name)s: %(message)s",
    stream=sys.stdout,
)

print("Total:", total([1.10, 2.20, 3.30]))
print("Discounted:", apply_discount(80, 60))

try:
    apply_discount(10, 150)
except ValueError:
    logger.exception("Could not apply discount")

# ---------- Levels filter messages ----------

logger.setLevel(logging.WARNING)
logger.info("You will not see this INFO message")
logger.warning("But you will see this WARNING")

# ---------- A handler with its own format ----------

buffer = io.StringIO()
handler = logging.StreamHandler(buffer)
handler.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
audit = logging.getLogger("audit")
audit.addHandler(handler)
audit.setLevel(logging.INFO)
audit.propagate = False  # do not also send to the root logger

audit.info("User %s logged in", "ana")
audit.error("User %s failed to pay", "ben")
print("Captured audit log:")
print(buffer.getvalue(), end="")

# ---------- A custom handler ----------


class CountingHandler(logging.Handler):
    """Count how many records of each level were logged."""

    def __init__(self) -> None:
        super().__init__()
        self.counts: dict[str, int] = {}

    def emit(self, record: logging.LogRecord) -> None:
        self.counts[record.levelname] = self.counts.get(record.levelname, 0) + 1


counter = CountingHandler()
metrics = logging.getLogger("metrics")
metrics.addHandler(counter)
metrics.propagate = False
metrics.setLevel(logging.DEBUG)
for level in [logging.INFO, logging.INFO, logging.ERROR]:
    metrics.log(level, "event")
print("Counts:", counter.counts)
