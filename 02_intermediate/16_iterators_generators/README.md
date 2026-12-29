# 16 Iterators and Generators

## What it is

- An **iterable** is anything you can loop over: a list, a string, a file, a
  dictionary.
- An **iterator** is an object that gives you the items of an iterable **one
  at a time**, and remembers where it is.
- A **generator** is the easiest way to create an iterator: a function that
  uses `yield`.

**Lazy evaluation** means computing a value only when it is needed, instead
of computing everything up front.

## Why it matters

Generators let you work with data that is too big for memory (a 10 GB log
file) or even endless (a stream of sensor readings), using very little
memory. They also let you build clean data pipelines from small steps.

## How a `for` loop really works

```python
numbers = [1, 2, 3]
iterator = iter(numbers)   # ask the iterable for an iterator
print(next(iterator))      # 1
print(next(iterator))      # 2
print(next(iterator))      # 3
# next(iterator)           # raises StopIteration: no more items
```

A `for` loop does exactly this: it calls `iter()` once, then `next()` again
and again until `StopIteration`.

## Writing an iterator class

An iterator class needs two methods. Together they form the **iterator
protocol**:

- `__iter__()` returns the iterator itself.
- `__next__()` returns the next item, or raises `StopIteration`.

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


for n in Countdown(3):
    print(n)   # 3, 2, 1
```

## Generator functions

A function that contains `yield` is a **generator function**. Calling it
does not run its body. It returns a **generator object**. Each `next()` runs
the body until the next `yield`, hands out that value and **pauses** there.

```python
def countdown(start):
    while start > 0:
        yield start
        start -= 1


gen = countdown(3)
print(next(gen))    # 3
print(list(gen))    # [2, 1]: the rest
```

This does the same job as the `Countdown` class in 6 lines instead of 12.

## Lazy evaluation and memory

```python
import sys

squares_list = [n * n for n in range(1_000_000)]
squares_gen = (n * n for n in range(1_000_000))
print(sys.getsizeof(squares_list))  # about 8 MB
print(sys.getsizeof(squares_gen))   # about 200 bytes
```

The generator computes each square only when asked. The parentheses version
is the **generator expression** you met in topic 14.

## Infinite generators

A generator can run forever. That is fine, because it only produces what you
ask for:

```python
def naturals():
    n = 1
    while True:
        yield n
        n += 1
```

Use `itertools.islice` to take a few items: `list(islice(naturals(), 5))`.

## `yield from`

`yield from iterable` yields every item of another iterable. It is useful
for delegating to another generator, or for recursion:

```python
def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


print(list(flatten([1, [2, [3, 4]], 5])))   # [1, 2, 3, 4, 5]
```

## Generator pipelines

Small generators can be chained. Each one pulls items from the one before
it, so only one item flows through at a time:

```python
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\n")


def non_empty(lines):
    return (line for line in lines if line.strip())


def errors_only(lines):
    return (line for line in lines if "ERROR" in line)


for line in errors_only(non_empty(read_lines("app.log"))):
    print(line)
```

## Useful `itertools`

| Function | What it does | Example result |
|---|---|---|
| `count(10)` | 10, 11, 12, ... forever | |
| `islice(it, 3)` | the first 3 items | |
| `chain([1, 2], [3])` | one sequence after another | 1, 2, 3 |
| `cycle("ab")` | a, b, a, b, ... forever | |
| `repeat("x", 3)` | x, x, x | |
| `accumulate([1, 2, 3])` | running totals | 1, 3, 6 |
| `groupby(sorted_items, key)` | groups of equal neighbours | |
| `batched("abcde", 2)` | chunks (Python 3.12+) | ab, cd, e |
| `pairwise([1, 2, 3])` | neighbours | (1, 2), (2, 3) |

## An iterator is used up

An iterator can be consumed only **once**. A list can be looped over many
times.

```python
gen = (n for n in range(3))
print(list(gen))  # [0, 1, 2]
print(list(gen))  # []
```

## Common mistakes

- **Looping over a generator twice.** The second loop gets nothing. Create a
  new generator, or store the items in a list.
- **Calling `len()` on a generator.** Generators do not know their length.
- **Forgetting to call the generator function.** `for x in countdown:` fails.
  Write `countdown(3)`.
- **Expecting code to run when you call a generator function.** Nothing
  runs until the first `next()`. Errors such as a bad argument also appear
  only then.
- **`return value` in a generator.** It ends the generator. The value is not
  yielded.

## Best practices

- Use a generator when you produce items one by one, especially many or
  endless items.
- Prefer generator functions over iterator classes; they are shorter.
- Build pipelines from small generators that each do one job.
- Use `itertools` instead of writing your own helpers.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 02_intermediate/16_iterators_generators
```

## Interview questions

1. **What is the difference between an iterable and an iterator?**
   An iterable can produce an iterator with `iter()`. An iterator produces
   items with `next()` and remembers its position. Every iterator is also an
   iterable.

2. **What does `yield` do?**
   It sends a value to the caller and pauses the function, keeping its local
   state. The next `next()` resumes right after the `yield`.

3. **Why are generators memory-efficient?**
   They produce one item at a time on demand instead of storing all items in
   memory.

4. **What does `yield from` do?**
   It yields every item from another iterable or generator, which makes
   delegation and recursive generators simple.

5. **What happens when a generator is exhausted?**
   `next()` raises `StopIteration`, and loops over it end immediately. It
   cannot be restarted.

## Summary

- `iter()` gets an iterator; `next()` gets the next item; `StopIteration`
  ends it.
- Iterator classes implement `__iter__` and `__next__`.
- Generator functions use `yield` and are paused between items.
- Generators are lazy and memory-efficient; they can even be infinite.
- `yield from` delegates; `itertools` offers ready-made building blocks.
- An iterator can be consumed only once.
