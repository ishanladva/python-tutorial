# Project 2: Expense Tracker with Tests

Build a command-line expense tracker that stores expenses in a CSV file and
prints summaries. This project uses everything from the Intermediate level:
modules, OOP and dataclasses, comprehensions, functional tools, type hints,
testing and logging.

## What you will build

```text
$ python expenses.py add 2026-01-05 food 12.50 Lunch with Ana
Added: 2026-01-05 food 12.50 Lunch with Ana

$ python expenses.py add 2026-01-20 travel 40 Train
Added: 2026-01-20 travel 40.00 Train

$ python expenses.py add 2026-02-02 food 7.25
Added: 2026-02-02 food 7.25

$ python expenses.py list --category food
1. 2026-01-05 food 12.50 Lunch with Ana
2. 2026-02-02 food 7.25
Total: 19.75

$ python expenses.py summary
travel: 40.00
food: 19.75
Total: 59.75

$ python expenses.py months
2026-01: 52.50
2026-02: 7.25

$ python expenses.py add 2026-02-01 food -3
Error: amount must be positive: '-3'
```

## New ideas in this project

### `Decimal` for money

Floats cannot store most decimal fractions exactly (topic 03). For money,
use `decimal.Decimal`, which stores decimal numbers exactly:

```python
from decimal import Decimal

print(0.1 + 0.2)                        # 0.30000000000000004
print(Decimal("0.1") + Decimal("0.2"))  # 0.3
print(Decimal("12.5").quantize(Decimal("0.01")))  # 12.50
```

Always create a `Decimal` from a **string**, not a float. `quantize` rounds
to a fixed number of decimal places. `Decimal("abc")` raises
`decimal.InvalidOperation`.

### `argparse` for command-line arguments

In Project 1 you read `sys.argv` yourself. The standard `argparse` module
does it for you: it checks the arguments, converts types and prints help
with `--help`. `build_parser()` in `expenses.py` is already written. Read it,
then try:

```bash
python expenses.py --help
python expenses.py add --help
```

`parse_args()` returns an object whose attributes hold the values, for
example `args.command`, `args.amount` and `args.month`. Bad arguments make
`argparse` exit with code 2.

### Keyword-only arguments

A bare `*` in a parameter list means every parameter after it must be passed
by name:

```python
def filter(self, *, start=None, end=None, category=None): ...

tracker.filter(category="food")      # OK
tracker.filter(date(2026, 1, 1))     # TypeError
```

This makes calls with several optional values clear.

## Steps

Open [expenses.py](expenses.py) and work through it in order. Run the tests
after each step:

```bash
pytest projects/02_expense_tracker
```

1. **`parse_amount`**: turn text into a `Decimal` with 2 decimal places.
2. **`Expense`**: a dataclass with validation in `__post_init__`, plus
   `__str__`, `to_row()` and `from_row()`.
3. **`ExpenseTracker`**: add, remove, totals, summaries, filters.
   Comprehensions, `sorted(key=...)` and `sum()` are your friends.
4. **CSV**: `save_csv()` and `load_csv()`. Log a warning for every bad row.
5. **Helpers**: `parse_month()` and `format_table()`.
6. **`main()`**: connect everything to the command line.

## Write your own tests

The provided tests in `test_expenses.py` check the required behaviour. A
real project needs more. Create `test_my_expenses.py` next to `expenses.py`
and add at least **five** tests of your own, for example:

- adding the same expense twice counts it twice;
- `filter()` with a `start` after `end` returns an empty list;
- `largest(0)` returns an empty list;
- descriptions with commas survive a save and load;
- `main()` prints a helpful error for a non-number amount.

Your tests can import the module directly:

```python
from expenses import Expense, ExpenseTracker
```

Use fixtures (`tmp_path`, `capsys`, `caplog`) and `pytest.mark.parametrize`
like the provided tests do.

## Try it

```bash
cd projects/02_expense_tracker
python expenses.py add 2026-01-05 food 12.50 Lunch
python expenses.py summary
```

The data goes into `expenses.csv` in the current folder. To try the official
solution, run `python solutions/expenses.py ...`.

## Stretch goals

- Add a `budget` command that warns when a category goes over a limit.
- Add `export --format json` that writes all expenses to a JSON file.
- Add a `--sort amount` option to `list`.
- Show a simple text bar chart of the category totals.
- Measure your test coverage with `pytest-cov`.

## What you practised

- Dataclasses with validation, class methods and dunder methods
- `Decimal` for exact money calculations
- Comprehensions, `sorted` with keys and `sum`
- CSV files, logging and error handling
- `argparse` and testing a command-line program with `capsys`
- Writing your own tests
