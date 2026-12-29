"""An expense tracker for the command line (official solution).

Usage examples:
    python expenses.py add 2026-01-05 food 12.50 Lunch with Ana
    python expenses.py list --month 2026-01
    python expenses.py summary
    python expenses.py months
    python expenses.py remove 2
"""

import argparse
import calendar
import csv
import datetime as dt
import logging
import sys
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path

logger = logging.getLogger(__name__)

DEFAULT_FILE = Path("expenses.csv")
CSV_FIELDS = ["date", "category", "amount", "description"]
CENT = Decimal("0.01")


def parse_amount(text: str) -> Decimal:
    """Turn text such as "12.5" into a positive Decimal with 2 decimal places."""
    try:
        amount = Decimal(text.strip())
    except InvalidOperation:
        raise ValueError(f"invalid amount: {text!r}") from None
    if not amount.is_finite() or amount <= 0:
        raise ValueError(f"amount must be positive: {text!r}")
    if amount != amount.quantize(CENT):
        raise ValueError(f"amount has more than 2 decimal places: {text!r}")
    return amount.quantize(CENT)


@dataclass
class Expense:
    """One expense."""

    date: dt.date
    category: str
    amount: Decimal
    description: str = ""

    def __post_init__(self) -> None:
        # Normalise and validate every new Expense in one place.
        self.category = self.category.strip().lower()
        if not self.category:
            raise ValueError("category must not be empty")
        if self.amount <= 0:
            raise ValueError("amount must be positive")
        self.amount = Decimal(self.amount).quantize(CENT)
        self.description = self.description.strip()

    def __str__(self) -> str:
        text = f"{self.date.isoformat()} {self.category} {self.amount:.2f}"
        return f"{text} {self.description}".rstrip()

    def to_row(self) -> dict[str, str]:
        """Return the expense as a dict of strings for csv.DictWriter."""
        return {
            "date": self.date.isoformat(),
            "category": self.category,
            "amount": f"{self.amount:.2f}",
            "description": self.description,
        }

    @classmethod
    def from_row(cls, row: dict[str, str]) -> "Expense":
        """Create an Expense from a CSV row. Raise ValueError for bad data."""
        try:
            day = dt.date.fromisoformat(row["date"])
            return cls(
                day,
                row["category"],
                parse_amount(row["amount"]),
                row.get("description") or "",
            )
        except (KeyError, TypeError) as error:
            raise ValueError(f"missing field: {error}") from None


class ExpenseTracker:
    """A collection of expenses with summaries."""

    def __init__(self, expenses: Iterable[Expense] = ()) -> None:
        self._expenses: list[Expense] = list(expenses)

    def __len__(self) -> int:
        return len(self._expenses)

    def __iter__(self) -> Iterator[Expense]:
        return iter(self._expenses)

    def add(self, expense: Expense) -> None:
        self._expenses.append(expense)

    def remove(self, number: int) -> Expense:
        """Remove and return expense number `number` (1-based)."""
        if not 1 <= number <= len(self._expenses):
            raise IndexError(f"there is no expense {number}")
        return self._expenses.pop(number - 1)

    def total(self, category: str | None = None) -> Decimal:
        wanted = category.strip().lower() if category else None
        return sum(
            (
                e.amount
                for e in self._expenses
                if wanted is None or e.category == wanted
            ),
            Decimal("0.00"),
        )

    def by_category(self) -> dict[str, Decimal]:
        """Return totals per category, largest total first (ties: A to Z)."""
        totals: dict[str, Decimal] = {}
        for expense in self._expenses:
            totals[expense.category] = (
                totals.get(expense.category, Decimal("0.00")) + expense.amount
            )
        ordered = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
        return dict(ordered)

    def monthly_totals(self) -> dict[str, Decimal]:
        """Return totals per month as {"YYYY-MM": total}, oldest month first."""
        totals: dict[str, Decimal] = {}
        for expense in self._expenses:
            month = expense.date.strftime("%Y-%m")
            totals[month] = totals.get(month, Decimal("0.00")) + expense.amount
        return dict(sorted(totals.items()))

    def filter(
        self,
        *,
        start: dt.date | None = None,
        end: dt.date | None = None,
        category: str | None = None,
    ) -> list[Expense]:
        """Return matching expenses, sorted by date (stable for equal dates)."""
        wanted = category.strip().lower() if category else None
        result = [
            e
            for e in self._expenses
            if (start is None or e.date >= start)
            and (end is None or e.date <= end)
            and (wanted is None or e.category == wanted)
        ]
        return sorted(result, key=lambda e: e.date)

    def largest(self, n: int = 3) -> list[Expense]:
        """Return the n biggest expenses, biggest first (ties: older first)."""
        return sorted(self._expenses, key=lambda e: (-e.amount, e.date))[:n]

    def save_csv(self, path: Path) -> None:
        with open(path, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
            writer.writeheader()
            writer.writerows(e.to_row() for e in self._expenses)

    @classmethod
    def load_csv(cls, path: Path) -> "ExpenseTracker":
        """Load expenses from a CSV file. A missing file gives an empty tracker."""
        tracker = cls()
        try:
            file = open(path, encoding="utf-8", newline="")
        except FileNotFoundError:
            return tracker
        with file:
            # start=2: line 1 of the file is the header.
            for line_number, row in enumerate(csv.DictReader(file), start=2):
                try:
                    tracker.add(Expense.from_row(row))
                except ValueError as error:
                    logger.warning("skipping line %d: %s", line_number, error)
        return tracker


def parse_month(text: str) -> tuple[dt.date, dt.date]:
    """Turn "2026-02" into (dt.date(2026, 2, 1), dt.date(2026, 2, 28))."""
    try:
        year_text, month_text = text.split("-")
        year, month = int(year_text), int(month_text)
        last_day = calendar.monthrange(year, month)[1]
    except ValueError:
        raise ValueError(f"invalid month (use YYYY-MM): {text!r}") from None
    return dt.date(year, month, 1), dt.date(year, month, last_day)


def format_table(expenses: Sequence[Expense]) -> str:
    """Format expenses as numbered lines with a total at the end."""
    if not expenses:
        return "No expenses."
    lines = [f"{number}. {expense}" for number, expense in enumerate(expenses, start=1)]
    total = sum((e.amount for e in expenses), Decimal("0.00"))
    lines.append(f"Total: {total:.2f}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line parser."""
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


def main(argv: Sequence[str] | None = None, path: Path = DEFAULT_FILE) -> int:
    """Run one command. Return 0 on success and 1 on an error."""
    args = build_parser().parse_args(argv)
    tracker = ExpenseTracker.load_csv(path)
    try:
        match args.command:
            case "add":
                expense = Expense(
                    dt.date.fromisoformat(args.date),
                    args.category,
                    parse_amount(args.amount),
                    " ".join(args.description),
                )
                tracker.add(expense)
                tracker.save_csv(path)
                print(f"Added: {expense}")
            case "list":
                start, end = parse_month(args.month) if args.month else (None, None)
                print(
                    format_table(
                        tracker.filter(start=start, end=end, category=args.category)
                    )
                )
            case "summary":
                for category, total in tracker.by_category().items():
                    print(f"{category}: {total:.2f}")
                print(f"Total: {tracker.total():.2f}")
            case "months":
                for month, total in tracker.monthly_totals().items():
                    print(f"{month}: {total:.2f}")
            case "remove":
                expense = tracker.remove(args.number)
                tracker.save_csv(path)
                print(f"Removed: {expense}")
    except (ValueError, IndexError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
    sys.exit(main())
