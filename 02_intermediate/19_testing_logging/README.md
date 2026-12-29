# 19 Testing and Logging

## What it is

- **Automated testing** means writing code that checks your code. A **test**
  runs a small piece of your program and checks the result with `assert`.
  You have used `pytest` to check your exercises since topic 01; now you
  will write tests yourself.
- **Logging** means recording what a program does while it runs, in a way
  you can switch on, off and redirect, unlike `print()`.

## Why it matters

Tests let you change code with confidence: if you break something, a test
fails at once. Logs tell you what happened in a running program, especially
in production, where you cannot use a debugger.

## Part 1: Testing with pytest

### A first test

```python
# shop.py
def total(prices: list[float]) -> float:
    return round(sum(prices), 2)
```

```python
# test_shop.py
from shop import total


def test_total() -> None:
    assert total([1.10, 2.20]) == 3.30


def test_total_empty() -> None:
    assert total([]) == 0
```

Run `pytest`. It finds files named `test_*.py` (or `*_test.py`) and runs
every function whose name starts with `test_`. When an `assert` fails,
pytest shows both values, so you see what went wrong.

### Arrange, act, assert

Most tests have three parts:

```python
def test_withdraw() -> None:
    account = BankAccount("Ana", 100)   # arrange: set up
    account.withdraw(30)                # act: do the thing
    assert account.balance == 70        # assert: check the result
```

### Testing exceptions and floats

```python
import pytest


def test_withdraw_too_much() -> None:
    account = BankAccount("Ana", 100)
    with pytest.raises(ValueError, match="Not enough"):
        account.withdraw(500)


def test_average() -> None:
    assert average([0.1, 0.2]) == pytest.approx(0.15)
```

### Parametrize

Run the same test with many inputs:

```python
@pytest.mark.parametrize(
    ("text", "expected"),
    [("hello", "HELLO"), ("", ""), ("MiXeD", "MIXED")],
)
def test_upper(text: str, expected: str) -> None:
    assert text.upper() == expected
```

### Fixtures

A **fixture** is a function that prepares something a test needs. A test
asks for a fixture by using its name as a parameter.

```python
@pytest.fixture
def account() -> BankAccount:
    return BankAccount("Ana", 100)


def test_deposit(account: BankAccount) -> None:
    account.deposit(50)
    assert account.balance == 150
```

Code after `yield` in a fixture runs after the test, for clean-up:

```python
@pytest.fixture
def connection():
    conn = sqlite3.connect(":memory:")
    yield conn
    conn.close()
```

Put fixtures shared by many test files in a file called `conftest.py`.
pytest loads it automatically.

### Built-in fixtures

| Fixture | Gives you |
|---|---|
| `tmp_path` | a new temporary folder (a `Path`) for each test |
| `capsys` | captured `print()` output: `capsys.readouterr().out` |
| `caplog` | captured log records |
| `monkeypatch` | temporarily replace attributes, environment variables, ... |

```python
def test_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    print("hi")
    assert capsys.readouterr().out == "hi\n"


def test_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("API_KEY", "test-key")
    assert load_settings().api_key == "test-key"
```

### Mocks

A **mock** is a fake object that stands in for something slow or
unpredictable, such as a web API. `unittest.mock` is in the standard
library:

```python
from unittest.mock import Mock

sender = Mock()
notify_user(sender, "ana@example.com")
sender.send.assert_called_once_with("ana@example.com", "Welcome!")
```

Prefer passing dependencies in as arguments (as `sender` above). Then you
rarely need to patch anything.

### Good tests

- Test one behaviour per test, and name the test after it.
- Test edge cases: empty inputs, zero, negative numbers, errors.
- Keep tests fast and independent. They must pass in any order.
- **Test-driven development (TDD):** write a failing test first, then the
  code that makes it pass, then tidy up.
- **Coverage** tools (such as `pytest-cov`) show which lines no test runs.

## Part 2: Logging

### Why not `print()`?

`print()` always goes to the screen and cannot be switched off. The
`logging` module gives every message a **level**, a timestamp and a source,
and lets you send messages to the screen, files or other systems.

### Levels

| Level | Use it for |
|---|---|
| `DEBUG` | detailed information for developers |
| `INFO` | normal events: "server started" |
| `WARNING` | something unexpected, but the program continues |
| `ERROR` | an operation failed |
| `CRITICAL` | the program may not be able to continue |

A logger only handles messages at or above its level.

### Basic use

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

logger.info("Starting import of %s", "data.csv")
logger.warning("Row %d is empty", 7)
```

- Call `basicConfig` **once**, at program start (for example, in `main()`).
- Each module gets its own logger: `logging.getLogger(__name__)`. Logger
  names form a tree (`app`, `app.db`), and messages travel up the tree.
- Pass values as arguments (`"Row %d", 7`) instead of f-strings. The text
  is only built if the message is actually shown.

### Logging exceptions

```python
try:
    process()
except ValueError:
    logger.exception("Processing failed")   # ERROR level + traceback
```

### Handlers and formatters

A **handler** decides where messages go. A **formatter** decides how they
look.

```python
handler = logging.FileHandler("app.log", encoding="utf-8")
handler.setFormatter(logging.Formatter("%(levelname)s:%(name)s:%(message)s"))
logger = logging.getLogger("app")
logger.addHandler(handler)
logger.setLevel(logging.DEBUG)
```

You can write your own handler by subclassing `logging.Handler` and
implementing `emit(record)`.

### Testing logs

pytest's `caplog` fixture captures log records:

```python
def test_warns(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING):
        process_orders([{"id": 1, "qty": 0}], logging.getLogger("shop"))
    assert "invalid quantity" in caplog.text
```

## Common mistakes

- **Tests that depend on each other** or on the order they run in.
- **Testing too much in one test.** When it fails, you do not know why.
- **Only testing the happy path.** Bugs live in edge cases.
- **Calling `basicConfig` in a library.** Only the application should
  configure logging. Libraries just call `getLogger(__name__)`.
- **Adding a handler every time a function runs.** Messages then appear
  twice, three times, ...
- **Logging secrets** such as passwords or API keys.

## Best practices

- Write a test for every bug you fix, so it never comes back.
- Use fixtures for setup and `parametrize` for many inputs.
- Use `logging.getLogger(__name__)` in every module.
- Use `%`-style arguments in log calls and `logger.exception` in `except`.
- Run tests in CI on every change.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 02_intermediate/19_testing_logging
```

**Bonus:** write your own test file, `my_test_slugify.py`, for a function
`slugify(text: str) -> str` that turns `"Hello, World!"` into
`"hello-world"`. Write at least five tests (including edge cases) **before**
you write the function. Run it with `pytest my_test_slugify.py`.

## Interview questions

1. **What is a pytest fixture?**
   A function that provides setup (and optional clean-up after `yield`) for
   tests. Tests request it by naming it as a parameter.

2. **How do you test that a function raises an exception?**
   `with pytest.raises(ValueError, match="message"):` around the call.

3. **What is the difference between a mock and a fixture?**
   A fixture prepares what a test needs. A mock is a fake object that
   replaces a real dependency and records how it was used. A fixture can
   return a mock.

4. **Why use `logging` instead of `print`?**
   Logging has levels, timestamps and logger names, can be configured or
   silenced without code changes and can send output to many destinations.

5. **Why use `logger.info("x=%s", x)` instead of an f-string?**
   The message is only formatted if the level is enabled, which saves work,
   and log tools can group messages by their template.

## Summary

- pytest runs `test_*` functions; `assert` checks results.
- Use `pytest.raises`, `pytest.approx`, `parametrize` and fixtures.
- Built-in fixtures: `tmp_path`, `capsys`, `caplog`, `monkeypatch`.
- `logging` has levels, loggers, handlers and formatters.
- Configure logging once in the application; use `getLogger(__name__)`
  everywhere.
