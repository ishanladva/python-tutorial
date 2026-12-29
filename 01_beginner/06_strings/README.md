# 06 Strings

## What it is

A **string** is a sequence of characters, such as `"hello"` or `"42"`. You
met strings in topic 01. This topic shows how to take strings apart, change
them and format them.

## Why it matters

Most data that programs handle is text: names, emails, messages, file
contents and web pages. Knowing how to work with strings is one of the most
useful Python skills.

## Length

`len()` gives the number of characters:

```python
print(len("hello"))  # 5
print(len(""))       # 0
```

## Indexing

Each character has a position number, called an **index**. The first index
is `0`. Negative indexes count from the end.

```text
 text:   P   y   t   h   o   n
 index:  0   1   2   3   4   5
        -6  -5  -4  -3  -2  -1
```

```python
word = "Python"
print(word[0])   # P
print(word[5])   # n
print(word[-1])  # n (the last character)
```

Using an index that does not exist, such as `word[10]`, causes an
`IndexError`.

## Slicing

A **slice** takes part of a string: `text[start:stop:step]`.

- `start` is included. If you leave it out, it starts at the beginning.
- `stop` is **not** included. If you leave it out, it goes to the end.
- `step` is the jump size. The default is 1.

```python
word = "Python"
print(word[0:2])   # Py
print(word[2:])    # thon
print(word[:3])    # Pyt
print(word[-3:])   # hon
print(word[::2])   # Pto
print(word[::-1])  # nohtyP (reversed)
```

Slices never cause an `IndexError`. `word[2:100]` simply gives `"thon"`.

## Strings cannot change

Strings are **immutable**. This means you cannot change a character in place.

```python
word = "cat"
# word[0] = "b"   # TypeError
word = "b" + word[1:]
print(word)  # bat
```

String methods do not change the original string. They return a **new**
string.

## String methods

A **method** is a function that belongs to a value. You call it with a dot:
`text.upper()`.

| Method | What it does | Example | Result |
|---|---|---|---|
| `upper()` | all uppercase | `"hi".upper()` | `"HI"` |
| `lower()` | all lowercase | `"Hi".lower()` | `"hi"` |
| `title()` | first letter of each word uppercase | `"ana lee".title()` | `"Ana Lee"` |
| `strip()` | remove spaces at both ends | `"  hi ".strip()` | `"hi"` |
| `replace(a, b)` | replace `a` with `b` | `"cat".replace("c", "b")` | `"bat"` |
| `find(x)` | index of `x`, or `-1` | `"hello".find("l")` | `2` |
| `count(x)` | how many times `x` appears | `"hello".count("l")` | `2` |
| `startswith(x)` | starts with `x`? | `"hello".startswith("he")` | `True` |
| `endswith(x)` | ends with `x`? | `"file.py".endswith(".py")` | `True` |
| `isdigit()` | only digits? | `"123".isdigit()` | `True` |
| `isalpha()` | only letters? | `"abc".isalpha()` | `True` |
| `isalnum()` | only letters and digits? | `"abc1".isalnum()` | `True` |

### `split()` and `join()`

`split()` cuts a string into parts. With no argument, it splits on any
spaces and ignores extra spaces. The result is a **list**, which you will
learn about in topic 07. For now, `len()` tells you how many parts there
are.

```python
words = "the quick  brown fox".split()
print(words)       # ['the', 'quick', 'brown', 'fox']
print(len(words))  # 4
print("a,b,c".split(","))  # ['a', 'b', 'c']
```

`join()` does the opposite. It glues parts together with a separator:

```python
print("-".join(["2026", "12", "29"]))  # 2026-12-29
```

## f-strings

An **f-string** puts values inside a string. Put `f` before the quote and
write expressions inside `{}`.

```python
name = "Ana"
age = 30
print(f"{name} is {age} years old.")  # Ana is 30 years old.
print(f"Next year: {age + 1}")        # Next year: 31
```

Add a **format specifier** after a colon to control how a value looks:

| Code | Meaning | Example | Result |
|---|---|---|---|
| `:.2f` | 2 decimal places | `f"{3.14159:.2f}"` | `3.14` |
| `:,` | thousands separator | `f"{1234567:,}"` | `1,234,567` |
| `:,.2f` | both | `f"{1234.5:,.2f}"` | `1,234.50` |
| `:>8` | right-align in 8 spaces | `f"{'hi':>8}"` | `      hi` |
| `:<8` | left-align | `f"{'hi':<8}"` | `hi      ` |
| `:^8` | centre | `f"{'hi':^8}"` | `   hi   ` |
| `:05` | pad with zeros | `f"{42:05}"` | `00042` |
| `=` | show the name too | `f"{age=}"` | `age=30` |

## Characters and numbers

Every character has a number code. `ord()` gives the code and `chr()` turns
a code back into a character.

```python
print(ord("A"))  # 65
print(chr(66))   # B
```

Letters are in order: `ord("b")` is `ord("a") + 1`.

## Common mistakes

- **Forgetting that indexes start at 0.** The first character is `text[0]`.
- **Forgetting that `stop` is not included.** `"Python"[0:3]` is `"Pyt"`.
- **Calling a method without saving the result.** `name.upper()` alone does
  nothing useful. Write `name = name.upper()`.
- **Forgetting the `f`.** `"{name}"` prints `{name}`, not the value.
- **Using `+` with numbers.** `"Total: " + 5` fails. Use an f-string:
  `f"Total: {5}"`.

## Best practices

- Use f-strings to build strings from values.
- Use `strip()` on user input to remove extra spaces.
- Use `lower()` before comparing text when case should not matter.
- Use `startswith()` and `endswith()` instead of slicing for simple checks.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 01_beginner/06_strings
```

## Interview questions

1. **What does it mean that strings are immutable?**
   You cannot change a string after you create it. Methods like `upper()`
   return a new string instead.

2. **How do you reverse a string in Python?**
   With a slice that has a step of -1: `text[::-1]`.

3. **What is the difference between `find()` and `index()`?**
   Both return the position of a substring. `find()` returns `-1` if it is
   not found. `index()` raises a `ValueError`.

4. **What does `" a  b ".split()` return?**
   `['a', 'b']`. With no argument, `split()` splits on any whitespace and
   ignores extra spaces.

5. **What is an f-string?**
   A string with `f` in front, like `f"Hi {name}"`. Expressions inside `{}`
   are replaced with their values.

## Summary

- `len()` gives the length. Indexes start at 0. Negative indexes count from
  the end.
- Slices `text[start:stop:step]` take parts of a string. `stop` is not
  included.
- Strings are immutable. Methods return new strings.
- Common methods: `upper`, `lower`, `strip`, `replace`, `find`, `split`,
  `join`.
- f-strings insert values: `f"{price:.2f}"`.
