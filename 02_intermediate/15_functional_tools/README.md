# 15 Functional Tools

## What it is

**Functional programming** is a style that builds programs from small
functions that take values and return new values, without changing anything
else. Python is not a purely functional language, but it has good tools for
this style:

- `lambda` for small, unnamed functions,
- `sorted`, `min` and `max` with a `key` function,
- `map` and `filter`,
- `functools.reduce` and `functools.partial`,
- `any`, `all` and the `operator` module.

## Why it matters

These tools let you say **what** you want ("sort people by age") instead of
**how** to do it step by step. The code gets shorter, and small pure
functions are easy to test and reuse.

## Functions are values (a reminder)

In topic 08 you saw that functions are values. You can pass them to other
functions. A function that takes or returns another function is called a
**higher-order function**.

```python
def shout(text):
    return text.upper()


def apply(func, value):
    return func(value)


print(apply(shout, "hi"))  # HI
```

## `lambda`

A **lambda** is a small function without a name, written in one expression:

```python
double = lambda x: x * 2      # works, but a def is better for named functions
print(double(4))              # 8

print((lambda a, b: a + b)(2, 3))  # 5
```

`lambda` can only contain a single expression: no statements, no
assignments. Use it for short throwaway functions, usually as an argument.
If you would give it a name, write a `def` instead (PEP 8 says so too).

## `sorted`, `min` and `max` with `key`

The `key` function is called on every item. Python compares the results
instead of the items:

```python
words = ["banana", "kiwi", "apple"]
print(sorted(words, key=len))          # ['kiwi', 'apple', 'banana']
print(max(words, key=len))             # banana

people = [{"name": "Ana", "age": 30}, {"name": "Ben", "age": 25}]
youngest = min(people, key=lambda p: p["age"])
by_age = sorted(people, key=lambda p: p["age"], reverse=True)
```

To sort by several things, return a **tuple**. Tuples compare item by item:

```python
sorted(people, key=lambda p: (p["age"], p["name"]))   # age, then name
```

Python's sort is **stable**: items with equal keys keep their original
order.

## `map` and `filter`

- `map(func, iterable)` calls `func` on every item.
- `filter(func, iterable)` keeps the items where `func` returns a truthy
  value.

Both return **lazy iterators**, which produce values only when you loop over
them. Wrap them in `list()` to see all values:

```python
numbers = [1, -2, 3, -4]
print(list(map(abs, numbers)))                    # [1, 2, 3, 4]
print(list(filter(lambda n: n > 0, numbers)))     # [1, 3]
print(list(map(str.upper, ["a", "b"])))           # ['A', 'B']
```

A comprehension often does the same job and is easier to read:

```python
[abs(n) for n in numbers]
[n for n in numbers if n > 0]
```

`map` shines when you already have a named function: `map(int, texts)`.

## `functools.reduce`

`reduce` combines all items into one value, two at a time:

```python
from functools import reduce

numbers = [1, 2, 3, 4]
product = reduce(lambda total, n: total * n, numbers, 1)   # 24
```

It computes `((((1 * 1) * 2) * 3) * 4)`. The last argument, `1`, is the
**initial value**. It is also the result for an empty list. Without it,
`reduce` fails on an empty list.

Many reductions already have a built-in: `sum`, `min`, `max`, `any`, `all`,
`math.prod`. Use those when you can.

## `functools.partial`

`partial` creates a new function with some arguments already filled in:

```python
from functools import partial

def power(base, exponent):
    return base**exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)
print(square(5), cube(2))   # 25 8
```

## `any` and `all`

```python
print(any(n > 10 for n in [1, 20, 3]))   # True: at least one
print(all(n > 0 for n in [1, 20, 3]))    # True: every one
print(any([]), all([]))                  # False True
```

## The `operator` module

`operator` contains ready-made functions for the operators, so you need fewer
lambdas:

```python
import operator
from operator import itemgetter

print(operator.add(2, 3))                       # 5
print(reduce(operator.mul, [1, 2, 3, 4], 1))     # 24
people = [{"name": "Ana", "age": 30}, {"name": "Ben", "age": 25}]
print(sorted(people, key=itemgetter("age")))     # same as lambda p: p["age"]
```

`attrgetter("name")` does the same for attributes: `obj.name`.

## Pure functions

A **pure function** returns a result that depends only on its arguments and
changes nothing outside itself. It does not modify its inputs, print or use
global variables.

```python
def add_tax(prices, rate):          # pure: returns a new list
    return [p * (1 + rate) for p in prices]
```

Pure functions are easy to test, reuse and combine.

## Common mistakes

- **Forgetting that `map` and `filter` are lazy.** `print(map(f, xs))` shows
  `<map object ...>`. Use `list(...)`. Also, you can loop over the result
  only once.
- **Assigning a lambda to a name.** Write a `def` instead; it gets a real
  name in error messages.
- **Using `reduce` without an initial value** on a list that might be empty.
- **Calling the key function.** `sorted(words, key=len())` is wrong. Pass
  the function itself: `key=len`.
- **Overusing lambdas and `map`.** A comprehension is often clearer.

## Best practices

- Use `key=` to sort and to find the min or max by a property.
- Prefer comprehensions over `map`/`filter` with a lambda.
- Prefer built-ins (`sum`, `max`, `any`) over `reduce`.
- Write small pure functions and combine them.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 02_intermediate/15_functional_tools
```

## Interview questions

1. **What is a lambda, and when should you use it?**
   A one-expression function without a name. Use it for short functions
   passed as arguments, such as a sort key. Use `def` for anything you
   would name or reuse.

2. **What does the `key` argument of `sorted` do?**
   It is a function applied to each item. Items are sorted by the results.
   Return a tuple to sort by several fields.

3. **What do `map` and `filter` return in Python 3?**
   Lazy iterators. They compute values only when you loop over them, and
   they can be used only once.

4. **What does `functools.reduce` do?**
   It combines the items of an iterable into a single value by applying a
   two-argument function cumulatively, optionally starting from an initial
   value.

5. **What is a pure function?**
   A function whose result depends only on its arguments and that has no
   side effects. It does not change its inputs or any outside state.

## Summary

- Functions are values; higher-order functions take or return functions.
- `lambda` writes small throwaway functions.
- `sorted`, `min` and `max` accept a `key` function.
- `map`, `filter`, `reduce` and `partial` transform and combine data.
- `any`, `all` and `operator` reduce the need for loops and lambdas.
- Prefer small pure functions and readable comprehensions.
