# 03 Operators

## What it is

An **operator** is a symbol that does something with values. For example,
`+` adds two numbers. The values on each side are called **operands**.

```python
total = 2 + 3  # + is the operator. 2 and 3 are the operands.
```

This topic covers three groups:

- **Arithmetic operators** do maths.
- **Comparison operators** compare values and give `True` or `False`.
- **Logical operators** combine `True` and `False` values.

## Why it matters

Programs calculate prices, check passwords and test conditions all the time.
Operators are how you do all of this.

## Arithmetic operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | add | `7 + 2` | `9` |
| `-` | subtract | `7 - 2` | `5` |
| `*` | multiply | `7 * 2` | `14` |
| `/` | divide | `7 / 2` | `3.5` |
| `//` | floor division (divide, then round down) | `7 // 2` | `3` |
| `%` | modulo (remainder) | `7 % 2` | `1` |
| `**` | power | `7 ** 2` | `49` |

Notes:

- `/` always gives a `float`, even for `4 / 2` (which is `2.0`).
- `//` rounds **down**, so `-7 // 2` is `-4`, not `-3`.
- `n % 2 == 0` is a common way to check if a number is even.
- `n % 10` gives the last digit of a positive whole number.

### Order of operations

Python follows the usual maths order. This is called **precedence**:

1. `()` brackets
2. `**` power
3. `*`, `/`, `//`, `%`
4. `+`, `-`

```python
print(2 + 3 * 4)    # 14
print((2 + 3) * 4)  # 20
```

When you are not sure, add brackets. They make the code easier to read.

### Operators with strings

`+` joins two strings. `*` repeats a string.

```python
print("Py" + "thon")  # Python
print("ha" * 3)       # hahaha
```

You cannot add a string and a number. Convert the number first:

```python
age = 30
print("Age: " + str(age))  # Age: 30
```

### Assignment operators

These are short ways to update a variable:

| Short form | Same as |
|---|---|
| `x += 3` | `x = x + 3` |
| `x -= 3` | `x = x - 3` |
| `x *= 3` | `x = x * 3` |
| `x /= 3` | `x = x / 3` |

## Comparison operators

A comparison gives a `bool`: `True` or `False`.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | equal to | `5 == 5` | `True` |
| `!=` | not equal to | `5 != 3` | `True` |
| `<` | less than | `3 < 5` | `True` |
| `>` | greater than | `3 > 5` | `False` |
| `<=` | less than or equal to | `5 <= 5` | `True` |
| `>=` | greater than or equal to | `4 >= 5` | `False` |

Python lets you **chain** comparisons:

```python
age = 25
print(18 <= age < 65)  # True
```

Strings are compared letter by letter: `"apple" < "banana"` is `True`.
Uppercase letters come before lowercase letters, so `"Z" < "a"` is `True`.

## Logical operators

| Operator | Result is `True` when |
|---|---|
| `and` | both sides are true |
| `or` | at least one side is true |
| `not` | the value is false |

```python
age = 20
has_ticket = True
print(age >= 18 and has_ticket)  # True
print(age < 12 or age > 65)      # False
print(not has_ticket)            # False
```

`not` runs first, then `and`, then `or`. Use brackets to make the order
clear: `(a or b) and c`.

**Short-circuit evaluation:** Python stops as soon as it knows the answer.
In `False and x`, Python never looks at `x`.

## Membership and identity

`in` checks if a value is inside another value:

```python
print("a" in "cat")   # True
print("z" in "cat")   # False
print("z" not in "cat")  # True
```

`is` checks if two names point to the very same object. Use it to check for
`None`:

```python
result = None
print(result is None)  # True
```

Use `==` to compare values. Use `is` only for `None`, `True` and `False`.

## Common mistakes

- **Using `=` instead of `==`.** `=` assigns a value. `==` compares values.
- **Expecting `/` to give an int.** `10 / 2` is `5.0`. Use `//` for a whole
  number.
- **Adding a string and a number.** `"Age: " + 30` fails. Use
  `"Age: " + str(30)`.
- **Forgetting precedence.** `2 + 3 * 4` is `14`, not `20`.
- **Comparing floats with `==`.** `0.1 + 0.2 == 0.3` is `False`, because
  computers store most decimals with tiny errors. Use `round()` or compare
  with a small tolerance.

## Best practices

- Put spaces around operators: `a + b`, not `a+b`.
- Use brackets when the order is not obvious.
- Use chained comparisons like `0 <= x <= 10`.
- Use `is None` and `is not None` to check for `None`.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 01_beginner/03_operators
```

## Interview questions

1. **What is the difference between `/` and `//`?**
   `/` is true division and always gives a float. `//` is floor division. It
   divides and then rounds down to the nearest whole number.

2. **What does the `%` operator do?**
   It gives the remainder of a division. For example, `7 % 3` is `1`.

3. **What is the difference between `==` and `is`?**
   `==` checks if two values are equal. `is` checks if two names point to
   the same object in memory.

4. **What is short-circuit evaluation?**
   Python stops evaluating `and` / `or` as soon as the result is known. In
   `False and f()`, the function `f()` never runs.

5. **Why is `0.1 + 0.2 == 0.3` False?**
   Floats are stored in binary, and most decimal fractions cannot be stored
   exactly. The sum is `0.30000000000000004`.

## Summary

- Arithmetic: `+ - * / // % **`. Brackets control the order.
- Comparison: `== != < > <= >=` give `True` or `False`. You can chain them.
- Logical: `and`, `or`, `not` combine booleans.
- `+` joins strings and `*` repeats them.
- `in` checks membership. `is None` checks for `None`.
