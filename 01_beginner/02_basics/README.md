# 02 Basics

## What it is

This topic covers the building blocks of every program:

- **Variables**: names that store values.
- **Data types**: the kind of value, such as a number or text.
- **Input and output**: getting values from the user and showing results.

## Why it matters

Every program stores, changes and shows data. You will use variables and
data types in every line of Python you write.

## Variables

A **variable** is a name that points to a value. You create one with `=`.
This is called **assignment**.

```python
name = "Ana"
age = 30
print(name)
print(age)
```

Output:

```text
Ana
30
```

You can give a variable a new value at any time:

```python
score = 10
score = 15
print(score)  # 15
```

### Naming rules

- Use letters, numbers and underscores: `user_name`, `total2`.
- Do not start with a number: `2total` is not allowed.
- Names are case-sensitive: `age` and `Age` are different variables.
- Do not use Python keywords such as `if`, `for` or `class`.
- PEP 8 style: use lowercase words joined by underscores. This is called
  **snake_case**. For example: `first_name`, `total_price`.
- Use UPPER_CASE for values that should not change. These are called
  **constants**. For example: `MAX_USERS = 100`.

## Data types

Every value has a **type**. These are the basic types:

| Type | Name | Example |
|---|---|---|
| `int` | whole number (integer) | `42`, `-7`, `0` |
| `float` | decimal number | `3.14`, `-0.5`, `2.0` |
| `str` | text (string) | `"hello"`, `'A'`, `""` |
| `bool` | true or false (boolean) | `True`, `False` |
| `NoneType` | no value | `None` |

Use `type()` to see the type of a value:

```python
print(type(42))       # <class 'int'>
print(type(3.14))     # <class 'float'>
print(type("hi"))     # <class 'str'>
print(type(True))     # <class 'bool'>
print(type(None))     # <class 'NoneType'>
```

To get only the name of the type as text, use `type(value).__name__`:

```python
print(type(42).__name__)  # int
```

`None` means "no value yet" or "nothing". It is not the same as `0` or `""`.

## Type conversion

You can change a value from one type to another. This is called
**type conversion** (or **casting**).

| Function | Converts to | Example | Result |
|---|---|---|---|
| `int()` | integer | `int("42")` | `42` |
| `float()` | decimal | `float("3.5")` | `3.5` |
| `str()` | string | `str(7)` | `"7"` |
| `bool()` | boolean | `bool("")` | `False` |

Notes:

- `int()` cuts off the decimal part. It does not round. `int(3.9)` is `3`
  and `int(-3.9)` is `-3`.
- `int("3.5")` fails. Convert to `float` first: `int(float("3.5"))` is `3`.
- `int()` and `float()` ignore spaces at the start and end:
  `int(" 42 ")` is `42`.
- `round(number, digits)` rounds a number: `round(3.14159, 2)` is `3.14`.

### Truthy and falsy values

`bool()` turns any value into `True` or `False`. These values become
`False`. They are called **falsy**:

- `0` and `0.0`
- `""` (an empty string)
- `None`
- `False`

Every other value is **truthy**. Be careful: `bool("0")` is `True`, because
`"0"` is a string that is not empty.

## Output with `print()`

`print()` can show many values. It puts a space between them.

```python
name = "Ana"
age = 30
print("Name:", name, "Age:", age)  # Name: Ana Age: 30
```

Two optional settings change how `print()` works:

- `sep` sets the text between values. The default is a space.
- `end` sets the text at the end. The default is a new line.

```python
print("a", "b", "c", sep="-")  # a-b-c
print("Loading", end="...")
print("done")                  # Loading...done
```

## Input with `input()`

`input()` shows a message and waits for the user to type something. It
always returns a **string**.

```python
name = input("What is your name? ")
print("Hello,", name)
```

To use the input as a number, convert it:

```python
age = int(input("How old are you? "))
print("Next year you will be", age + 1)
```

You will learn about `+` in the next topic.

## Common mistakes

- **Forgetting that `input()` returns a string.** `input()` gives `"5"`,
  not `5`. Use `int()` or `float()` to convert it.
- **Converting a decimal string with `int()`.** `int("2.5")` fails. Use
  `float("2.5")`, or `int(float("2.5"))` for a whole number.
- **Thinking `int()` rounds.** `int(2.9)` is `2`. Use `round()` to round.
- **Expecting `bool("False")` to be `False`.** Any non-empty string is
  truthy, so it is `True`.
- **Using a variable before you create it.** This gives a `NameError`.

## Best practices

- Choose names that explain the value: `price`, not `p`.
- Use snake_case for variables and UPPER_CASE for constants.
- Convert user input as soon as you read it.
- Use `None` when a value is missing, not a made-up value like `-1`.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 01_beginner/02_basics
```

## Interview questions

1. **What is a variable in Python?**
   A name that points to a value in memory. You create it with `=`.

2. **Name the basic data types in Python.**
   `int`, `float`, `str`, `bool` and `NoneType` (the type of `None`).

3. **What type does `input()` return?**
   Always `str`. You must convert it to use it as a number.

4. **What is the difference between `int(2.7)` and `round(2.7)`?**
   `int(2.7)` cuts off the decimal part and gives `2`. `round(2.7)` rounds
   to the nearest whole number and gives `3`.

5. **Which values are falsy in Python?**
   `0`, `0.0`, `""`, `None` and `False` (and empty collections, which you
   will meet in topic 07).

## Summary

- A variable is a name for a value. Create it with `=`.
- Basic types: `int`, `float`, `str`, `bool`, `None`.
- Use `type()` to check a type, and `int()`, `float()`, `str()`, `bool()` to
  convert.
- `print()` shows values. `sep` and `end` change its format.
- `input()` reads text from the user. It always returns a string.
