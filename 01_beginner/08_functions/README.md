# 08 Functions

## What it is

A **function** is a named block of code that does one job. You write it
once and **call** (run) it as many times as you like. You have already used
built-in functions such as `print()`, `len()` and `sorted()`. Now you will
write your own.

## Why it matters

Functions let you:

- **reuse** code instead of copying it,
- **name** a piece of logic so the code is easier to read,
- **test** small parts of a program on their own.

Every exercise in this course is a function, so you already know how to
fill one in. This topic explains how they really work.

## Defining and calling a function

```python
def greet():
    print("Hello!")


greet()  # Hello!
greet()  # Hello!
```

- `def` starts the **definition**. Then come the name, brackets and a colon.
- The indented block is the **body**. It runs only when you call the
  function.
- Name functions with verbs in snake_case: `send_email`, `calculate_total`.

## Parameters and arguments

A **parameter** is a name in the definition. An **argument** is the value
you pass when you call the function.

```python
def greet(name):        # name is a parameter
    print(f"Hello, {name}!")


greet("Ana")            # "Ana" is an argument
```

## Return values

`return` sends a value back to the caller and ends the function at once.

```python
def square(n):
    return n * n


result = square(4)
print(result)  # 16
```

A function without `return` gives back `None`.

To return several values, separate them with commas. Python packs them into
a tuple, and you can unpack it:

```python
def min_max(numbers):
    return min(numbers), max(numbers)


low, high = min_max([3, 1, 4])
print(low, high)  # 1 4
```

## Default values

A parameter can have a **default value**. The caller may leave it out.

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print(greet("Ana"))             # Hello, Ana!
print(greet("Ana", "Welcome"))  # Welcome, Ana!
```

Parameters with defaults must come after parameters without defaults.

## Keyword arguments

You can pass arguments by name. These are called **keyword arguments**.
The order then does not matter:

```python
print(greet(greeting="Hi", name="Ben"))  # Hi, Ben!
```

Arguments passed by position are called **positional arguments**.

## `*args` and `**kwargs`

`*args` collects any number of extra positional arguments into a tuple:

```python
def total(*numbers):
    return sum(numbers)


print(total(1, 2, 3))  # 6
print(total())         # 0
```

`**kwargs` collects any number of extra keyword arguments into a dictionary:

```python
def describe(**details):
    for key, value in details.items():
        print(f"{key}: {value}")


describe(name="Ana", city="Rome")
```

The names `args` and `kwargs` are only a convention. The `*` and `**` are
what matter.

You can also use `*` and `**` when you **call** a function, to unpack a list
or a dictionary into arguments: `total(*[1, 2, 3])`.

## Docstrings

A **docstring** is a string on the first line of a function body. It
explains what the function does. Tools and editors show it as help.

```python
def area(width, height):
    """Return the area of a rectangle."""
    return width * height


help(area)
```

From now on, every function in this course has a docstring.

## Scope

**Scope** is the part of a program where a name can be used.

- A variable created inside a function is **local**. It exists only while
  the function runs.
- A variable created outside all functions is **global**. Functions can
  read it.

```python
TAX_RATE = 0.2  # global


def price_with_tax(price):
    tax = price * TAX_RATE  # tax is local
    return price + tax


print(price_with_tax(100))  # 120.0
# print(tax)  # NameError: tax only exists inside the function
```

Python looks up a name in this order: **L**ocal, **E**nclosing function,
**G**lobal, **B**uilt-in. This is called the **LEGB rule**.

To **change** a global variable inside a function, you must declare it with
`global`. This is usually a bad idea. Return a value instead.

## Functions are values

A function is a value like any other. You can store it in a variable, put it
in a list or pass it to another function:

```python
def shout(text):
    return text.upper()


def apply(func, value):
    return func(value)


print(apply(shout, "hi"))  # HI
```

Note: `shout` (no brackets) is the function itself. `shout("hi")` calls it.

## Inner functions and closures

A function can be defined inside another function. The inner function can
read the variables of the outer one, even after the outer function has
finished. This is called a **closure**.

```python
def make_multiplier(factor):
    def multiply(n):
        return n * factor
    return multiply


double = make_multiplier(2)
print(double(5))  # 10
```

To **change** a variable of the outer function, declare it with `nonlocal`:

```python
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter
```

## Common mistakes

- **Forgetting to call the function.** `greet` does nothing. Write `greet()`.
- **Printing instead of returning.** If a function prints its result, the
  caller cannot use the value. Prefer `return`.
- **Code after `return`.** It never runs.
- **Using a mutable default value.** `def add(item, items=[])` shares the
  same list between all calls. Use `items=None`, then
  `if items is None: items = []`.
- **Changing global variables.** It makes code hard to follow. Pass values
  in as arguments and return results.

## Best practices

- One function, one job. Keep functions short.
- Use clear verb names and write a docstring.
- Prefer **pure functions**: functions that only use their arguments, return
  a result and change nothing else. They are easy to test.
- Use default values for optional settings.
- Use keyword arguments when a call has many arguments, to make it clear.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 01_beginner/08_functions
```

## Interview questions

1. **What is the difference between a parameter and an argument?**
   A parameter is the name in the function definition. An argument is the
   actual value passed in a call.

2. **What does a function return if it has no `return` statement?**
   `None`.

3. **What are `*args` and `**kwargs`?**
   `*args` collects extra positional arguments into a tuple. `**kwargs`
   collects extra keyword arguments into a dictionary.

4. **Why is a mutable default argument a problem?**
   Default values are created once, when the function is defined. A list or
   dict default is shared by every call, so changes leak between calls. Use
   `None` as the default and create the list inside the function.

5. **What is a closure?**
   An inner function that remembers variables from the function it was
   created in, even after that function has returned.

## Summary

- `def name(parameters):` defines a function. `name(arguments)` calls it.
- `return` sends a value back. No `return` means `None`.
- Default values, keyword arguments, `*args` and `**kwargs` make functions
  flexible.
- Variables inside a function are local. Python follows the LEGB rule.
- Functions are values. Inner functions can form closures.
- Write a docstring and keep each function focused on one job.
