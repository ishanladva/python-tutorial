# 24 Performance

## What it is

**Performance** work means making a program use less time or memory. It has
three steps:

1. **Measure**: find out how slow it really is (**benchmarking**).
2. **Profile**: find out *where* the time goes (**profiling**).
3. **Improve** the slowest part, then measure again.

## Why it matters

Fast code saves money on servers and keeps users happy. But most code is
fast enough already, and "optimised" code is often harder to read. Donald
Knuth's famous warning applies: "premature optimisation is the root of all
evil." Measure first; optimise only what matters.

## Measuring time

For a quick measurement, use `time.perf_counter()`, a high-resolution clock:

```python
import time

start = time.perf_counter()
total = sum(range(10_000_000))
print(f"{time.perf_counter() - start:.3f} seconds")
```

For small pieces of code, use `timeit`. It runs the code many times and
avoids common measuring mistakes:

```python
import timeit

print(timeit.timeit("sum(range(1000))", number=10_000))
print(timeit.timeit(lambda: sorted([3, 1, 2]), number=100_000))
```

From the terminal:

```bash
python -m timeit "'-'.join(str(n) for n in range(100))"
```

## Profiling

A **profiler** records how much time each function takes. `cProfile` is in
the standard library:

```bash
python -m cProfile -s cumulative my_script.py
```

Or from code:

```python
import cProfile
import pstats

profiler = cProfile.Profile()
profiler.runcall(main)
stats = pstats.Stats(profiler).sort_stats("tottime")
stats.print_stats(5)   # the top 5 functions
```

- `tottime`: time spent in the function itself.
- `cumtime`: time including all the functions it calls.

Start with the function that has the largest `tottime`. That is the
**bottleneck**.

## Algorithms beat micro-optimisations

**Big-O notation** describes how the work grows with the input size `n`:

| Big-O | Name | Example | n = 1,000,000 |
|---|---|---|---|
| O(1) | constant | dict lookup, `x in set` | 1 step |
| O(log n) | logarithmic | binary search (`bisect`) | ~20 steps |
| O(n) | linear | loop over a list, `x in list` | 1,000,000 steps |
| O(n log n) | linearithmic | `sorted()` | ~20,000,000 steps |
| O(n²) | quadratic | a loop inside a loop | 1,000,000,000,000 steps |

Turning an O(n²) algorithm into O(n) helps far more than any small trick.

## Choose the right data structure

| Task | Slow | Fast |
|---|---|---|
| "Is x in the collection?" | `x in a_list` (O(n)) | `x in a_set` (O(1)) |
| Look up by key | search a list of pairs | `dict` |
| Add/remove at the front | `list.insert(0, x)`, `list.pop(0)` | `collections.deque` |
| Count things | nested loops | `collections.Counter` |
| Keep the smallest k items | sort everything | `heapq.nsmallest(k, items)` |

```python
# O(n * m): for every item in a, scan all of b
common = [x for x in a if x in b]

# O(n + m): build a set once, then each lookup is O(1)
b_set = set(b)
common = [x for x in a if x in b_set]
```

## Pythonic code is often faster

- Built-in functions (`sum`, `min`, `max`, `sorted`, `any`) run in C.
- Comprehensions are faster than loops that call `append`.
- `"".join(parts)` is much faster than `+=` in a loop for building strings.
- Local variables are faster than global ones inside hot loops.
- Generators save memory when you do not need all items at once.

## Caching

**Caching** (or **memoisation**) stores results so repeated calls with the
same arguments are instant. `functools.lru_cache` does it for you:

```python
from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(300))          # instant; without the cache, longer than the universe's age
print(fib.cache_info())  # hits, misses, current size
```

- `@functools.cache` is the same as `@lru_cache(maxsize=None)`.
- `maxsize=128` keeps only the 128 most recently used results (LRU means
  "least recently used" are dropped first).
- Arguments must be hashable.
- Only cache **pure** functions (same input, same output, no side effects).

## Measuring memory

```python
import sys
import tracemalloc

print(sys.getsizeof([0] * 1000))          # bytes for the list object

tracemalloc.start()
data = [str(n) for n in range(100_000)]
current, peak = tracemalloc.get_traced_memory()
print(f"peak: {peak / 1_000_000:.1f} MB")
tracemalloc.stop()
```

## When Python itself is too slow

- Use processes for CPU-bound work on many cores (topic 21).
- Use libraries written in C, such as **NumPy** for numbers.
- Try **PyPy**, an alternative Python with a just-in-time compiler.
- Write the hot part in a compiled language (Cython, Rust with PyO3, C).

## Common mistakes

- **Optimising without measuring.** The slow part is rarely where you think.
- **Measuring once.** Results vary; use `timeit`, which repeats the code.
- **Micro-optimising an O(n²) algorithm** instead of changing the algorithm.
- **`x in list` inside a loop** over a large list.
- **Caching functions with side effects** or unbounded caches that eat
  memory.
- **Making code unreadable** for a gain nobody notices.

## Best practices

- Write clear code first. Optimise only measured bottlenecks.
- Keep a benchmark or test that proves the speed-up.
- Prefer better algorithms and data structures over tricks.
- Use built-ins, comprehensions, `join`, `set`, `dict`, `deque`, `heapq`.
- Use `lru_cache` for expensive pure functions.

## Exercises

Open [exercises.py](exercises.py). Some tests check speed as well as
correctness. Check your work with:

```bash
pytest 03_advanced/24_performance
```

## Interview questions

1. **How do you find out why a Python program is slow?**
   Profile it with `cProfile` (and `pstats`) to see which functions use the
   most time, then focus on the biggest bottleneck.

2. **Why is `x in a_set` faster than `x in a_list`?**
   Sets use a hash table, so a lookup is O(1) on average. A list must be
   scanned item by item, which is O(n).

3. **What does `functools.lru_cache` do?**
   It memoises a function: results are stored by argument, so repeated calls
   return instantly. `maxsize` limits how many results are kept.

4. **Why is `"".join(parts)` better than `+=` in a loop?**
   Strings are immutable, so each `+=` may copy the whole string so far,
   which is O(n²) overall. `join` computes the size once and copies once.

5. **What is the difference between `timeit` and `cProfile`?**
   `timeit` measures how long a small piece of code takes, accurately, by
   repeating it. `cProfile` shows how time is distributed across all the
   functions of a larger program.

## Summary

- Measure, profile, improve, then measure again.
- `time.perf_counter` and `timeit` measure; `cProfile` and `pstats` profile.
- Big-O matters most: choose good algorithms and data structures.
- Built-ins, comprehensions, `join`, sets and dicts are fast.
- `lru_cache` memoises pure functions; `tracemalloc` measures memory.
