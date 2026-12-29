# 04 Conditions

## What it is

A **condition** is a question with a yes or no answer, such as "is the user
older than 18?". Python uses conditions to choose which code to run. This is
called **branching**.

Python has two tools for this:

- `if`, `elif` and `else`
- `match` and `case`

## Why it matters

Without conditions, a program always does the same thing. With conditions,
it can react: show an error for a wrong password, give a discount to
students or stop a game when the player loses.

## `if`

```python
age = 20
if age >= 18:
    print("You can vote.")
print("Done.")
```

Rules:

- The line with `if` ends with a colon `:`.
- The code that belongs to the `if` is **indented** by 4 spaces. This group
  of lines is called a **block**.
- The block runs only when the condition is `True`.
- `print("Done.")` is not indented, so it always runs.

## `else`

`else` runs when the condition is `False`.

```python
age = 15
if age >= 18:
    print("You can vote.")
else:
    print("You are too young to vote.")
```

## `elif`

`elif` means "else if". Use it to check more than two cases. Python checks
from top to bottom and runs **only the first** block whose condition is true.

```python
score = 75
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("Fail")
```

Output: `C`. Python never checks the `else`, because `score >= 70` was true.

## Combining conditions

Use `and`, `or` and `not` from topic 03:

```python
age = 30
is_member = True
if age >= 18 and is_member:
    print("Welcome to the club.")
```

## Nested conditions

You can put an `if` inside another `if`. This is called **nesting**.

```python
has_ticket = True
age = 10
if has_ticket:
    if age < 12:
        print("Child seat")
    else:
        print("Adult seat")
else:
    print("Please buy a ticket.")
```

Too much nesting is hard to read. Often you can use `and` or `elif`
instead.

## Truthy values in conditions

A condition does not have to be `True` or `False`. Python uses the truthy
and falsy rules from topic 02.

```python
name = ""
if name:
    print("Hello,", name)
else:
    print("Name is empty.")
```

## Conditional expressions

A **conditional expression** picks one of two values in a single line:

```python
age = 20
status = "adult" if age >= 18 else "minor"
print(status)  # adult
```

Use it only for short, simple choices.

## `match`

`match` compares one value against several **patterns**. Each pattern starts
with `case`. It is useful when you check one value against many fixed
options.

```python
command = "stop"
match command:
    case "start":
        print("Starting")
    case "stop":
        print("Stopping")
    case _:
        print("Unknown command")
```

- `case _:` matches anything. It works like `else`. The `_` is called the
  **wildcard**.
- Use `|` to mean "or" inside a pattern: `case "Saturday" | "Sunday":`.
- Add `if` after a pattern to add an extra check. This is called a
  **guard**: `case n if n < 0:`.

```python
number = -5
match number:
    case 0:
        print("zero")
    case n if n < 0:
        print("negative")
    case _:
        print("positive")
```

In `case n if n < 0:`, the name `n` catches the value, then the guard
checks it.

## Common mistakes

- **Forgetting the colon.** `if age > 18` needs a `:` at the end.
- **Wrong indentation.** All lines in a block must have the same
  indentation. Use 4 spaces.
- **Using `=` instead of `==`.** `if x = 5:` is a syntax error.
- **Wrong order of `elif`.** Check the most specific case first. If you
  check `score >= 60` before `score >= 90`, every high score gets the
  wrong grade.
- **Writing `if x == "a" or "b":`.** This is always true, because `"b"` is
  truthy. Write `if x == "a" or x == "b":`.

## Best practices

- Keep conditions simple. Give complex conditions a name first:
  `is_weekend = day == "Saturday" or day == "Sunday"`.
- Return or print early to avoid deep nesting.
- Use `match` when you compare one value against many fixed options.
- Use `if value:` to check for empty strings, but `if value is None:` to
  check for `None`.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 01_beginner/04_conditions
```

## Interview questions

1. **What is the difference between `if`/`elif` and several separate `if`
   statements?**
   In an `if`/`elif` chain, only the first true branch runs. Separate `if`
   statements are all checked, so more than one can run.

2. **What does `case _:` do in a `match` statement?**
   It is the wildcard pattern. It matches any value, so it works like a
   default or `else` branch.

3. **What is a conditional expression?**
   A one-line choice between two values: `a if condition else b`.

4. **Why is `if x == "a" or "b":` a bug?**
   It is read as `(x == "a") or "b"`. The string `"b"` is truthy, so the
   condition is always true.

5. **What is a guard in a `match` statement?**
   An `if` after a pattern, such as `case n if n > 0:`. The case only
   matches when the pattern matches **and** the guard is true.

## Summary

- `if` runs a block when a condition is true. `elif` checks more cases.
  `else` handles everything else.
- Blocks are marked by a colon and 4 spaces of indentation.
- Only the first true branch of an `if`/`elif` chain runs.
- `x if condition else y` picks one of two values.
- `match` compares one value against patterns. `_` matches anything, `|`
  means "or" and `if` adds a guard.
