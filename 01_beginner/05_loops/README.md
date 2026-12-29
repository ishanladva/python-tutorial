# 05 Loops

## What it is

A **loop** runs the same block of code many times. Each run is called an
**iteration**. Python has two loops:

- `for` runs once for each item in a sequence, such as the numbers 1 to 10
  or the letters in a word.
- `while` runs as long as a condition is true.

## Why it matters

Computers are good at repeating work. Loops let you add up a thousand
numbers, check every letter in a password or keep a game running until the
player quits, with only a few lines of code.

## `for` loops with `range()`

`range()` creates a sequence of whole numbers.

| Call | Numbers |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 5)` | 1, 2, 3, 4 |
| `range(0, 10, 2)` | 0, 2, 4, 6, 8 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

The **stop** value is never included.

```python
for i in range(1, 4):
    print("Round", i)
```

Output:

```text
Round 1
Round 2
Round 3
```

The variable `i` gets the next number on each iteration. If you do not need
the variable, name it `_`:

```python
for _ in range(3):
    print("Hello")
```

## `for` loops over strings

A `for` loop can go through each character of a string:

```python
for letter in "cat":
    print(letter)
```

Output:

```text
c
a
t
```

## The accumulator pattern

To build a result step by step, start with an empty value before the loop,
then update it inside the loop. This is called the **accumulator
pattern**.

```python
total = 0
for number in range(1, 6):
    total += number
print(total)  # 15
```

It also works with strings:

```python
result = ""
for letter in "abc":
    result = letter + result
print(result)  # cba
```

## `while` loops

A `while` loop checks its condition before every iteration. It stops when
the condition becomes false.

```python
count = 3
while count > 0:
    print(count)
    count -= 1
print("Go!")
```

Output:

```text
3
2
1
Go!
```

Use `while` when you do not know in advance how many iterations you need.

**Warning:** if the condition never becomes false, the loop never stops.
This is called an **infinite loop**. Press `Ctrl+C` in the terminal to stop
it.

## `break` and `continue`

- `break` leaves the loop at once.
- `continue` skips the rest of this iteration and goes to the next one.

```python
for n in range(1, 10):
    if n == 5:
        break
    print(n)  # 1, 2, 3, 4
```

```python
for n in range(1, 6):
    if n % 2 == 0:
        continue
    print(n)  # 1, 3, 5
```

A common pattern is `while True:` with a `break` inside. The loop runs until
something inside it says stop.

## `else` on a loop

A loop can have an `else` block. It runs only if the loop finished **without**
a `break`.

```python
for n in range(2, 5):
    if n == 10:
        print("Found 10")
        break
else:
    print("10 was not found")
```

This is useful for searching: the `else` means "we looked at everything and
did not find it".

## Nested loops

A loop inside another loop is called a **nested loop**. The inner loop runs
completely for each iteration of the outer loop.

```python
for row in range(1, 4):
    line = ""
    for col in range(1, 4):
        line += str(row * col) + " "
    print(line)
```

Output:

```text
1 2 3
2 4 6
3 6 9
```

## Common mistakes

- **Off-by-one errors.** `range(1, 10)` stops at 9. Use `range(1, 11)` to
  include 10.
- **Forgetting to update the `while` variable.** The loop never ends.
- **Resetting the accumulator inside the loop.** Put `total = 0` **before**
  the loop, not inside it.
- **Wrong indentation.** A line that is not indented runs once after the
  loop, not on every iteration.
- **Thinking loop `else` means "if the loop did not run".** It means "if the
  loop did not `break`".

## Best practices

- Use `for` when you know what to loop over. Use `while` when you wait for a
  condition.
- Give the loop variable a clear name: `for letter in word:`.
- Use `_` for a loop variable you do not use.
- Keep loop bodies short. Move complex logic into a function (topic 08).

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 01_beginner/05_loops
```

## Interview questions

1. **What is the difference between a `for` loop and a `while` loop?**
   A `for` loop goes through the items of a sequence. A `while` loop repeats
   as long as a condition is true.

2. **What is the difference between `break` and `continue`?**
   `break` ends the loop. `continue` skips to the next iteration.

3. **When does the `else` block of a loop run?**
   When the loop ends normally, without `break`.

4. **What does `range(10, 0, -2)` produce?**
   10, 8, 6, 4, 2. The stop value 0 is not included.

5. **How do you stop an infinite loop?**
   In code, make sure the condition becomes false or use `break`. In the
   terminal, press `Ctrl+C`.

## Summary

- `for` loops over a sequence. `range(start, stop, step)` makes number
  sequences and never includes `stop`.
- `while` loops while a condition is true. Make sure it can become false.
- `break` leaves a loop. `continue` jumps to the next iteration.
- A loop's `else` runs only when the loop did not `break`.
- The accumulator pattern builds a result step by step.
