"""An expense tracker for the command line.

Usage examples:
    python expenses.py add 2026-01-05 food 12.50 Lunch with Ana
    python expenses.py list --month 2026-01
    python expenses.py summary
    python expenses.py months
    python expenses.py remove 2

Complete every part marked "Write your code here", then run:
    pytest projects/02_expense_tracker
The README explains each step.
"""

import argparse
import calendar  # noqa: F401 (you will need it in parse_month)
import csv  # noqa: F401 (you will need it for the CSV methods)
import datetime as dt
import logging
import sys
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass  # noqa: F401 (use it for Expense)
from decimal import Decimal, InvalidOperation  # noqa: F401
from pathlib import Path

logger = logging.getLogger(__name__)

DEFAULT_FILE = Path("expenses.csv")
CSV_FIELDS = ["date", "category", "amount", "description"]
CENT = Decimal("0.01")


# ---------- Step 1: amounts ----------


def parse_amount(text: str) -> Decimal:
    """Turn text into a positive Decimal with exactly 2 decimal places.

    Raise ValueError if the text is not a finite number, is 0 or less, or
    has more than 2 decimal places. Hint: Decimal(...).quantize(CENT).

    Sample: parse_amount("12.5") -> Decimal("12.50")
    """
    # Write your code here.
    raise NotImplementedError


# ---------- Step 2: the Expense dataclass ----------


class Expense:
    """One expense. Make this a @dataclass with these fields, in this order:

        date: dt.date
        category: str
        amount: Decimal
        description: str = ""

    __post_init__ must:
        - strip and lowercase the category; raise ValueError if it is empty
        - raise ValueError if amount <= 0, and quantize amount to CENT
        - strip the description

    str(expense) -> "2026-01-05 food 12.50 Lunch" (no trailing space when
    the description is empty).

    to_row() -> {"date": "2026-01-05", "category": "food",
                 "amount": "12.50", "description": "Lunch"}

    Expense.from_row(row) -> a classmethod that does the opposite. Raise
    ValueError for any bad or missing field (also for a missing key).
    """

    # Write your code here.


# ---------- Step 3: the tracker ----------


class ExpenseTracker:
    """A collection of expenses with summaries."""

    def __init__(self, expenses: Iterable[Expense] = ()) -> None:
        # Write your code here.
        raise NotImplementedError

    def __len__(self) -> int:
        # Write your code here.
        raise NotImplementedError

    def __iter__(self) -> Iterator[Expense]:
        # Write your code here.
        raise NotImplementedError

    def add(self, expense: Expense) -> None:
        # Write your code here.
        raise NotImplementedError

    def remove(self, number: int) -> Expense:
        """Remove and return expense number `number` (1-based).

        Raise IndexError(f"there is no expense {number}") if it does not exist.
        """
        # Write your code here.
        raise NotImplementedError

    def total(self, category: str | None = None) -> Decimal:
        """Return the total of all expenses, or of one category.

        Compare categories case-insensitively, ignoring spaces at the ends.
        """
        # Write your code here.
        raise NotImplementedError

    def by_category(self) -> dict[str, Decimal]:
        """Return totals per category, largest total first (ties: A to Z)."""
        # Write your code here.
        raise NotImplementedError

    def monthly_totals(self) -> dict[str, Decimal]:
        """Return totals per month as {"YYYY-MM": total}, oldest month first."""
        # Write your code here.
        raise NotImplementedError

    def filter(
        self,
        *,
        start: dt.date | None = None,
        end: dt.date | None = None,
        category: str | None = None,
    ) -> list[Expense]:
        """Return matching expenses, sorted by date.

        start and end are inclusive. Expenses on the same date keep the
        order in which they were added. The * makes all arguments
        keyword-only.
        """
        # Write your code here.
        raise NotImplementedError

    def largest(self, n: int = 3) -> list[Expense]:
        """Return the n biggest expenses, biggest first (ties: older first)."""
        # Write your code here.
        raise NotImplementedError

    # ---------- Step 4: CSV files ----------

    def save_csv(self, path: Path) -> None:
        """Write a header line (CSV_FIELDS) and one row per expense."""
        # Write your code here.
        raise NotImplementedError

    @classmethod
    def load_csv(cls, path: Path) -> "ExpenseTracker":
        """Load expenses from a CSV file written by save_csv().

        A missing file gives an empty tracker. For each bad row, log a
        warning "skipping line <n>: <error>" (the header is line 1) and
        continue.
        """
        # Write your code here.
        raise NotImplementedError


# ---------- Step 5: helpers for the command line ----------


def parse_month(text: str) -> tuple[dt.date, dt.date]:
    """Turn "YYYY-MM" into the first and last day of that month.

    Raise ValueError for bad text. Hint: calendar.monthrange().
    Sample: parse_month("2026-02") -> (dt.date(2026, 2, 1), dt.date(2026, 2, 28))
    """
    # Write your code here.
    raise NotImplementedError


def format_table(expenses: Sequence[Expense]) -> str:
    """Format expenses as numbered lines, then "Total: <sum>".

    Sample:
        1. 2026-01-05 food 12.50 Lunch
        2. 2026-01-06 fun 2.00
        Total: 14.50
    An empty list gives "No expenses.".
    """
    # Write your code here.
    raise NotImplementedError


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line parser. This function is complete."""
    parser = argparse.ArgumentParser(
        prog="expenses", description="Track your expenses."
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="add an expense")
    add.add_argument("date", help="the date, as YYYY-MM-DD")
    add.add_argument("category", help="for example food or travel")
    add.add_argument("amount", help="for example 12.50")
    add.add_argument("description", nargs="*", help="optional words")

    listing = commands.add_parser("list", help="list expenses")
    listing.add_argument("--month", help="only this month, as YYYY-MM")
    listing.add_argument("--category", help="only this category")

    commands.add_parser("summary", help="totals per category")
    commands.add_parser("months", help="totals per month")

    remove = commands.add_parser("remove", help="remove an expense")
    remove.add_argument("number", type=int, help="the number shown by list")
    return parser


# ---------- Step 6: the command line ----------


def main(argv: Sequence[str] | None = None, path: Path = DEFAULT_FILE) -> int:
    """Run one command. Return 0 on success and 1 on an error.

    Parse argv with build_parser(), load the tracker from path, then:
        add      -> add the expense, save, print "Added: <expense>"
        list     -> print format_table() of the filtered expenses
        summary  -> print "<category>: <total>" lines, then "Total: <total>"
        months   -> print "<YYYY-MM>: <total>" lines
        remove   -> remove, save, print "Removed: <expense>"
    All amounts are printed with 2 decimals. On ValueError or IndexError,
    print "Error: <message>" to sys.stderr and return 1 (and save nothing).
    """
    # Write your code here.
    raise NotImplementedError


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
    sys.exit(main())
