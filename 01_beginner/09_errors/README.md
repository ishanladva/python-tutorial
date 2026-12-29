# 09 Errors

## What it is

An **exception** is an error that happens while a program runs. For example,
dividing by zero or converting `"abc"` to a number. When an exception
happens and nothing handles it, Python stops the program and prints a
**traceback**: a report of where the error happened.

**Exception handling** means catching these errors and reacting to them, so
the program does not crash.

## Why it matters

Real programs meet bad input, missing files and broken network connections.
Good programs expect these problems, show helpful messages and keep
working.

## Reading a traceback

```python
number = int("abc")
```

```text
Traceback (most recent call last):
  File "example.py", line 1, in <module>
    number = int("abc")
ValueError: invalid literal for int() with base 10: 'abc'
```

Read it from the **bottom up**:

1. The last line gives the exception type (`ValueError`) and a message.
2. The lines above show the file and line number where it happened.

## Common built-in exceptions

| Exception | When it happens | Example |
|---|---|---|
| `ValueError` | right type, wrong value | `int("abc")` |
| `TypeError` | wrong type | `"a" + 1` |
| `ZeroDivisionError` | dividing by zero | `1 / 0` |
| `IndexError` | list index out of range | `[1, 2][5]` |
| `KeyError` | missing dictionary key | `{}["x"]` |
| `NameError` | unknown variable name | `print(undefined)` |
| `AttributeError` | unknown method or attribute | `"hi".push()` |
| `FileNotFoundError` | file does not exist | `open("missing.txt")` |

## `try` and `except`

Put risky code in a `try` block. If an exception happens, Python jumps to
the matching `except` block.

```python
try:
    number = int("abc")
except ValueError:
    print("That is not a number.")
```

Always name the exception type you expect. A bare `except:` catches
**everything**, even bugs and `Ctrl+C`, which hides real problems.

### Several exceptions

```python
try:
    result = 10 / int(text)
except ValueError:
    print("Please type a number.")
except ZeroDivisionError:
    print("Zero is not allowed.")
```

To handle several types the same way, use a tuple:
`except (ValueError, ZeroDivisionError):`.

### Getting the error message

`as` gives you the exception object:

```python
try:
    int("abc")
except ValueError as error:
    print("Problem:", error)
```

## `else` and `finally`

- `else` runs only if the `try` block raised **no** exception.
- `finally` runs **always**, with or without an exception. Use it for
  clean-up work, such as closing a connection.

```python
try:
    number = int("42")
except ValueError:
    print("Not a number.")
else:
    print("Converted:", number)
finally:
    print("Done.")
```

Output:

```text
Converted: 42
Done.
```

## Raising exceptions

Use `raise` to signal an error yourself. This is useful when a function gets
a value it cannot work with.

```python
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return age
```

To check the type of a value, use `isinstance(value, type)`. It returns
`True` or `False`:

```python
def set_name(name):
    if not isinstance(name, str):
        raise TypeError("Name must be a string.")
    return name
```

Note that `True` and `False` count as `int` values, so
`isinstance(True, int)` is `True`.

The caller can then catch it:

```python
try:
    set_age(-5)
except ValueError as error:
    print(error)  # Age cannot be negative.
```

Inside an `except` block, a plain `raise` re-raises the same exception. Use
this when you want to log or clean up and then let the error continue.

## Custom exceptions

You can create your own exception type. You will learn about classes in
topic 13. For now, this pattern is all you need:

```python
class InsufficientFundsError(Exception):
    """Raised when an account does not have enough money."""


raise InsufficientFundsError("Balance is too low.")
```

A custom exception makes errors easier to understand and to catch.

## Two styles: LBYL and EAFP

- **LBYL** ("look before you leap") checks first:
  `if key in data: value = data[key]`.
- **EAFP** ("easier to ask forgiveness than permission") tries first and
  handles the error: `try: value = data[key] except KeyError: ...`.

Python code often uses EAFP, especially when the check and the action could
get out of sync (for example, a file that is deleted between the check and
the read).

## Common mistakes

- **Using a bare `except:`.** It hides bugs. Catch specific exceptions.
- **Putting too much code in `try`.** Keep the `try` block small, so you know
  which line can fail.
- **Silently ignoring errors.** `except ValueError: pass` hides problems.
  At least log or explain why it is safe to ignore.
- **Using exceptions for normal control flow everywhere.** A simple `if` is
  often clearer.
- **Raising `Exception`.** Raise a specific type such as `ValueError`, so the
  caller can catch it precisely.

## Best practices

- Catch the most specific exception you can.
- Write clear messages: `raise ValueError(f"Invalid age: {age}")`.
- Use `finally` (or `with`, topic 10) for clean-up code.
- Let unexpected errors crash during development. They show you bugs.
- Validate input at the edges of your program, such as user input or files.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 01_beginner/09_errors
```

## Interview questions

1. **What is the difference between an error and an exception?**
   In Python, most runtime errors are exceptions: objects that can be raised
   and caught. A syntax error is found before the program runs and cannot be
   caught by the code that contains it.

2. **When do the `else` and `finally` blocks run?**
   `else` runs only if the `try` block did not raise an exception.
   `finally` always runs, whether an exception happened or not.

3. **Why should you avoid a bare `except:`?**
   It catches every exception, including `KeyboardInterrupt` and real bugs
   like `NameError`. This hides problems and makes debugging hard.

4. **How do you create a custom exception?**
   Define a class that inherits from `Exception`:
   `class MyError(Exception): pass`.

5. **What is EAFP?**
   "Easier to ask forgiveness than permission". You try an action and handle
   the exception if it fails, instead of checking every condition first.

## Summary

- An exception is a runtime error. Read tracebacks from the bottom up.
- `try` / `except` catches exceptions. Name the exact type.
- `else` runs on success. `finally` always runs.
- `raise` signals an error. Create custom exceptions with
  `class MyError(Exception):`.
- Keep `try` blocks small and messages clear.
