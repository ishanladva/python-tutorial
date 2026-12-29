# 14 Comprehensions

## What it is

A **comprehension** builds a new list, set or dictionary from another
sequence, in a single expression. It is a short form of the "empty list,
loop, append" pattern you used since topic 05.

```python
# Loop version
squares = []
for n in range(1, 6):
    squares.append(n * n)

# Comprehension version
squares = [n * n for n in range(1, 6)]   # [1, 4, 9, 16, 25]
```

## Why it matters

Comprehensions are shorter, often faster and, when kept simple, easier to
read than loops. You will see them in almost every Python codebase.

## List comprehensions

The general form is:

```text
[expression for item in iterable]
[expression for item in iterable if condition]
```

Read it from the middle: "for each item in the iterable, if the condition is
true, keep the expression".

```python
numbers = [1, 2, 3, 4, 5, 6]
evens = [n for n in numbers if n % 2 == 0]        # [2, 4, 6]
words = ["Hi", "there"]
upper = [w.upper() for w in words]                # ['HI', 'THERE']
```

An **iterable** is anything you can loop over: lists, strings, ranges,
dictionaries, files and more.

### Choosing a value with `if ... else`

To **transform** every item in one of two ways, put a conditional expression
(topic 04) at the **front**:

```python
labels = ["even" if n % 2 == 0 else "odd" for n in range(4)]
# ['even', 'odd', 'even', 'odd']
```

- `if` at the **end** filters items out.
- `if ... else` at the **front** chooses a value for every item.

## Nested comprehensions

You can use more than one `for`. They run in the same order as nested loops:

```python
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [n for row in matrix for n in row]      # [1, 2, 3, 4, 5, 6]

# Same as:
flat = []
for row in matrix:
    for n in row:
        flat.append(n)
```

A comprehension can also contain another comprehension:

```python
grid = [[0 for _ in range(3)] for _ in range(2)]   # [[0, 0, 0], [0, 0, 0]]
```

## Set comprehensions

Use curly brackets to build a set. Duplicates disappear:

```python
lengths = {len(w) for w in ["hi", "yo", "cat"]}   # {2, 3}
```

## Dictionary comprehensions

Use curly brackets and `key: value`:

```python
words = ["apple", "kiwi"]
sizes = {w: len(w) for w in words}               # {'apple': 5, 'kiwi': 4}

prices = {"pen": 1.5, "book": 12.0}
cheap = {k: v for k, v in prices.items() if v < 5}   # {'pen': 1.5}
swapped = {v: k for k, v in prices.items()}           # {1.5: 'pen', 12.0: 'book'}
```

## Generator expressions

With round brackets you get a **generator expression**. It produces items
one at a time instead of building a whole list. This saves memory. Use it
directly inside functions such as `sum()`, `max()`, `any()` and `all()`:

```python
total = sum(n * n for n in range(1_000_000))
has_negative = any(n < 0 for n in [3, -1, 4])     # True
all_short = all(len(w) < 5 for w in ["hi", "yo"])  # True
```

You will learn how generators work in topic 16.

## Readability rules

Comprehensions are great for simple transformations. They get hard to read
quickly. Use a normal loop when:

- you need more than two `for` clauses or several conditions,
- the expression needs several steps,
- you need side effects such as `print()` (a comprehension should only build
  a value).

## Common mistakes

- **Putting `if ... else` at the end.** `[x for x in xs if x > 0 else 0]` is
  a syntax error. Write `[x if x > 0 else 0 for x in xs]`.
- **Wrong order of nested `for`s.** Write them in the same order as nested
  loops: outer first.
- **Using a comprehension for side effects.** `[print(x) for x in xs]` builds
  a useless list. Use a loop.
- **Making one giant comprehension.** Split it, or use a loop.
- **Using `[]` when you only need to loop once.** `sum([x for x in xs])`
  builds a list for nothing. `sum(x for x in xs)` is better.

## Best practices

- Keep each comprehension on one line, or split it over a few lines at
  `for` and `if`.
- Use clear names: `[price * 1.2 for price in prices]`, not
  `[p * 1.2 for p in l]`.
- Use generator expressions inside `sum`, `any`, `all`, `min` and `max`.
- Prefer a loop when it is clearer.

## Exercises

Open [exercises.py](exercises.py). Solve every exercise with a
comprehension. Check your work with:

```bash
pytest 02_intermediate/14_comprehensions
```

## Interview questions

1. **What is a list comprehension?**
   A compact way to build a list from an iterable:
   `[expression for item in iterable if condition]`.

2. **What is the difference between `[x for x in xs]` and
   `(x for x in xs)`?**
   The first builds a whole list in memory. The second is a generator
   expression that produces items lazily, one at a time.

3. **How do you write a dictionary comprehension?**
   `{key_expr: value_expr for item in iterable}`, for example
   `{w: len(w) for w in words}`.

4. **Where does `if` go in a comprehension?**
   At the end to filter items; as `a if cond else b` at the front to choose
   a value for every item.

5. **When should you not use a comprehension?**
   When the logic is complex, needs side effects or becomes hard to read. A
   plain loop is clearer then.

## Summary

- `[expr for x in xs if cond]` builds a list. `{...}` builds a set or dict.
- `if` at the end filters; `a if c else b` at the front chooses values.
- Nested `for`s go in the same order as nested loops.
- `(expr for x in xs)` is a lazy generator expression; use it in `sum`,
  `any`, `all`.
- Keep comprehensions short and readable.
