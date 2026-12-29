import dataclasses
import datetime as dt
import logging
from decimal import Decimal
from pathlib import Path

import pytest

from tools.loader import load

exp = load(__file__, learner="expenses.py", solution="solutions/expenses.py")

D = Decimal


def make(day: str, category: str, amount: str, description: str = ""):
    return exp.Expense(dt.date.fromisoformat(day), category, D(amount), description)


@pytest.fixture
def tracker():
    return exp.ExpenseTracker(
        [
            make("2026-01-05", "food", "12.50", "Lunch"),
            make("2026-01-20", "travel", "40.00", "Train"),
            make("2026-02-02", "food", "7.25"),
            make("2026-02-14", "fun", "40.00", "Cinema"),
            make("2026-01-05", "food", "3.00", "Coffee"),
        ]
    )


@pytest.fixture
def path(tmp_path: Path) -> Path:
    return tmp_path / "expenses.csv"


# ---------- parse_amount ----------


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("12.5", D("12.50")),
        ("3", D("3.00")),
        (" 0.01 ", D("0.01")),
        ("1000.00", D("1000.00")),
    ],
)
def test_parse_amount(text, expected):
    result = exp.parse_amount(text)
    assert result == expected
    assert str(result) == str(expected)


@pytest.mark.parametrize("text", ["", "abc", "0", "-5", "1.234", "nan", "inf", "1,50"])
def test_parse_amount_invalid(text):
    with pytest.raises(ValueError):
        exp.parse_amount(text)


# ---------- Expense ----------


def test_expense_is_dataclass():
    assert dataclasses.is_dataclass(exp.Expense)
    names = [f.name for f in dataclasses.fields(exp.Expense)]
    assert names == ["date", "category", "amount", "description"]


def test_expense_normalises_fields():
    expense = exp.Expense(dt.date(2026, 1, 1), "  Food ", D("5"), "  snack ")
    assert expense.category == "food"
    assert expense.amount == D("5.00")
    assert expense.description == "snack"


def test_expense_default_description():
    assert make("2026-01-01", "food", "1").description == ""


@pytest.mark.parametrize(
    ("category", "amount"), [("", "5"), ("  ", "5"), ("food", "0"), ("food", "-1")]
)
def test_expense_invalid(category, amount):
    with pytest.raises(ValueError):
        exp.Expense(dt.date(2026, 1, 1), category, D(amount))


def test_expense_str():
    assert (
        str(make("2026-01-05", "food", "12.5", "Lunch"))
        == "2026-01-05 food 12.50 Lunch"
    )
    assert str(make("2026-01-05", "food", "12.5")) == "2026-01-05 food 12.50"


def test_expense_row_round_trip():
    expense = make("2026-01-05", "food", "12.5", "Lunch, with Ana")
    row = expense.to_row()
    assert row == {
        "date": "2026-01-05",
        "category": "food",
        "amount": "12.50",
        "description": "Lunch, with Ana",
    }
    assert exp.Expense.from_row(row) == expense


@pytest.mark.parametrize(
    "row",
    [
        {"date": "2026-13-01", "category": "food", "amount": "1", "description": ""},
        {"date": "2026-01-01", "category": "", "amount": "1", "description": ""},
        {"date": "2026-01-01", "category": "food", "amount": "x", "description": ""},
        {"date": "2026-01-01", "category": "food"},
    ],
)
def test_expense_from_row_invalid(row):
    with pytest.raises(ValueError):
        exp.Expense.from_row(row)


# ---------- ExpenseTracker basics ----------


def test_tracker_len_and_iter(tracker):
    assert len(tracker) == 5
    assert [e.category for e in tracker][:2] == ["food", "travel"]


def test_tracker_empty():
    empty = exp.ExpenseTracker()
    assert len(empty) == 0
    assert empty.total() == D("0")
    assert empty.by_category() == {}
    assert empty.monthly_totals() == {}
    assert empty.largest() == []


def test_trackers_are_independent():
    first = exp.ExpenseTracker()
    second = exp.ExpenseTracker()
    first.add(make("2026-01-01", "food", "1"))
    assert len(second) == 0


def test_add_and_remove(tracker):
    tracker.add(make("2026-03-01", "rent", "900"))
    assert len(tracker) == 6
    removed = tracker.remove(2)
    assert removed.description == "Train"
    assert len(tracker) == 5


@pytest.mark.parametrize("number", [0, -1, 6])
def test_remove_invalid(tracker, number):
    with pytest.raises(IndexError):
        tracker.remove(number)
    assert len(tracker) == 5


# ---------- Summaries ----------


def test_total(tracker):
    assert tracker.total() == D("102.75")
    assert tracker.total("food") == D("22.75")
    assert tracker.total(" FOOD ") == D("22.75")
    assert tracker.total("rent") == D("0")


def test_by_category(tracker):
    result = tracker.by_category()
    assert result == {"fun": D("40.00"), "travel": D("40.00"), "food": D("22.75")}
    assert list(result) == ["fun", "travel", "food"]


def test_monthly_totals(tracker):
    tracker.add(make("2025-12-31", "food", "1"))
    result = tracker.monthly_totals()
    assert result == {
        "2025-12": D("1.00"),
        "2026-01": D("55.50"),
        "2026-02": D("47.25"),
    }
    assert list(result) == ["2025-12", "2026-01", "2026-02"]


def test_filter_by_dates(tracker):
    result = tracker.filter(start=dt.date(2026, 1, 6), end=dt.date(2026, 2, 2))
    assert [e.description for e in result] == ["Train", ""]


def test_filter_by_category_sorted_by_date(tracker):
    result = tracker.filter(category="Food")
    assert [str(e) for e in result] == [
        "2026-01-05 food 12.50 Lunch",
        "2026-01-05 food 3.00 Coffee",
        "2026-02-02 food 7.25",
    ]


def test_filter_no_arguments_returns_all(tracker):
    assert len(tracker.filter()) == 5


def test_filter_is_keyword_only(tracker):
    with pytest.raises(TypeError):
        tracker.filter(dt.date(2026, 1, 1))


def test_largest(tracker):
    result = tracker.largest(3)
    assert [e.description for e in result] == ["Train", "Cinema", "Lunch"]
    assert len(tracker.largest()) == 3
    assert len(tracker.largest(10)) == 5


# ---------- CSV ----------


def test_save_and_load(tracker, path):
    tracker.save_csv(path)
    loaded = exp.ExpenseTracker.load_csv(path)
    assert list(loaded) == list(tracker)


def test_save_csv_format(path):
    exp.ExpenseTracker([make("2026-01-05", "food", "12.5", "Lunch")]).save_csv(path)
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines == ["date,category,amount,description", "2026-01-05,food,12.50,Lunch"]


def test_load_missing_file(path):
    assert len(exp.ExpenseTracker.load_csv(path)) == 0


def test_load_skips_bad_rows(path, caplog):
    path.write_text(
        "date,category,amount,description\n"
        "2026-01-05,food,12.50,Lunch\n"
        "not-a-date,food,1,\n"
        "2026-01-06,food,abc,\n"
        "2026-01-07,travel,5,Bus\n",
        encoding="utf-8",
    )
    with caplog.at_level(logging.WARNING):
        loaded = exp.ExpenseTracker.load_csv(path)
    assert [e.description for e in loaded] == ["Lunch", "Bus"]
    warnings = [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING]
    assert len(warnings) == 2
    assert warnings[0].startswith("skipping line 3")
    assert warnings[1].startswith("skipping line 4")


# ---------- parse_month and format_table ----------


@pytest.mark.parametrize(
    ("text", "start", "end"),
    [
        ("2026-02", dt.date(2026, 2, 1), dt.date(2026, 2, 28)),
        ("2028-02", dt.date(2028, 2, 1), dt.date(2028, 2, 29)),
        ("2026-12", dt.date(2026, 12, 1), dt.date(2026, 12, 31)),
    ],
)
def test_parse_month(text, start, end):
    assert exp.parse_month(text) == (start, end)


@pytest.mark.parametrize("text", ["2026", "2026-13", "abc-01", "2026-02-01", ""])
def test_parse_month_invalid(text):
    with pytest.raises(ValueError):
        exp.parse_month(text)


def test_format_table():
    expenses = [
        make("2026-01-05", "food", "12.5", "Lunch"),
        make("2026-01-06", "fun", "2"),
    ]
    assert exp.format_table(expenses) == (
        "1. 2026-01-05 food 12.50 Lunch\n2. 2026-01-06 fun 2.00\nTotal: 14.50"
    )


def test_format_table_empty():
    assert exp.format_table([]) == "No expenses."


# ---------- main (the command line) ----------


def run(capsys, path, *args):
    code = exp.main(list(args), path)
    captured = capsys.readouterr()
    return code, captured.out, captured.err


def test_main_add_and_list(capsys, path):
    code, out, _ = run(
        capsys, path, "add", "2026-01-05", "Food", "12.5", "Lunch", "with", "Ana"
    )
    assert code == 0
    assert out == "Added: 2026-01-05 food 12.50 Lunch with Ana\n"
    run(capsys, path, "add", "2026-02-01", "travel", "3")
    code, out, _ = run(capsys, path, "list")
    assert out == (
        "1. 2026-01-05 food 12.50 Lunch with Ana\n"
        "2. 2026-02-01 travel 3.00\n"
        "Total: 15.50\n"
    )


def test_main_list_filters(capsys, path, tracker):
    tracker.save_csv(path)
    _, out, _ = run(capsys, path, "list", "--month", "2026-02", "--category", "food")
    assert out == "1. 2026-02-02 food 7.25\nTotal: 7.25\n"


def test_main_list_empty(capsys, path):
    assert run(capsys, path, "list") == (0, "No expenses.\n", "")


def test_main_summary(capsys, path, tracker):
    tracker.save_csv(path)
    _, out, _ = run(capsys, path, "summary")
    assert out == "fun: 40.00\ntravel: 40.00\nfood: 22.75\nTotal: 102.75\n"


def test_main_months(capsys, path, tracker):
    tracker.save_csv(path)
    _, out, _ = run(capsys, path, "months")
    assert out == "2026-01: 55.50\n2026-02: 47.25\n"


def test_main_remove(capsys, path, tracker):
    tracker.save_csv(path)
    code, out, _ = run(capsys, path, "remove", "2")
    assert code == 0
    assert out == "Removed: 2026-01-20 travel 40.00 Train\n"
    assert len(exp.ExpenseTracker.load_csv(path)) == 4


@pytest.mark.parametrize(
    "args",
    [
        ["add", "2026-02-30", "food", "1"],
        ["add", "2026-01-01", "food", "-3"],
        ["add", "2026-01-01", " ", "3"],
        ["list", "--month", "2026-13"],
        ["remove", "1"],
    ],
)
def test_main_errors(capsys, path, args):
    code, out, err = run(capsys, path, *args)
    assert code == 1
    assert out == ""
    assert err.startswith("Error: ")
    assert not path.exists()


def test_main_unknown_command(path):
    with pytest.raises(SystemExit) as info:
        exp.main(["fly"], path)
    assert info.value.code == 2
