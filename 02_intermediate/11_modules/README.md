# 11 Modules

## What it is

A **module** is a Python file that other code can use. Every `.py` file is a
module. A **package** is a folder of modules. The **standard library** is
the large set of modules that comes with Python, such as `math`, `random`,
`datetime` and `json`.

You have already used modules: `import json` and `from pathlib import Path`
in topic 10.

## Why it matters

- Modules split a big program into small files that are easy to find and
  change.
- You can reuse your own code in many programs.
- The standard library gives you thousands of ready-made tools, so you do
  not have to write everything yourself.

## Importing

There are four common forms:

```python
import math                      # use as math.sqrt(16)
from math import sqrt            # use as sqrt(16)
import datetime as dt            # use as dt.date.today()
from math import sqrt, pi        # several names at once
```

| Form | When to use it |
|---|---|
| `import module` | Most of the time. The prefix shows where a name comes from. |
| `from module import name` | When you use a name often and it is clear on its own. |
| `import module as alias` | When the name is long or has a common short form. |

Avoid `from module import *`. It brings in every name, so readers cannot
tell where a name came from, and names can clash.

## How Python finds modules

When you write `import geometry`, Python looks in the folders listed in
`sys.path`, in order:

1. the folder of the script you ran,
2. the folders in the `PYTHONPATH` environment variable,
3. the standard library,
4. the `site-packages` folder, where `pip` installs packages.

The first match wins. This is why you must **never** name your own file
`random.py` or `json.py`: it hides the standard library module.

## Writing your own module

Any `.py` file is a module. If `greetings.py` contains:

```python
def hello(name):
    """Return a greeting."""
    return f"Hello, {name}!"
```

then another file in the same folder can use it:

```python
import greetings

print(greetings.hello("Ana"))
```

## `if __name__ == "__main__":`

You met this in the to-do project. Each module has a variable `__name__`.

- When you **run** the file, `__name__` is `"__main__"`.
- When you **import** the file, `__name__` is the module name.

```python
def main():
    print("Running as a script")


if __name__ == "__main__":
    main()
```

The code inside the `if` runs only when the file is run directly, not when
it is imported.

## Packages

A **package** is a folder with an `__init__.py` file. This topic contains a
small package called `geometry`:

```text
11_modules/
├── examples.py
└── geometry/
    ├── __init__.py
    ├── shapes.py
    └── units.py
```

```python
from geometry import shapes
from geometry.units import cm_to_inches
import geometry

print(shapes.circle_area(2))
print(cm_to_inches(10))
print(geometry.square_area(3))  # re-exported in __init__.py
```

`__init__.py` runs when the package is first imported. It often imports the
most useful names, so users can write `geometry.square_area` instead of
`geometry.shapes.square_area`.

### Relative imports

Inside a package, a module can import its neighbours with a dot:

```python
# inside geometry/shapes.py
from .units import cm_to_inches   # "." means "this package"
```

Relative imports only work inside packages, not in a script you run
directly.

## A tour of the standard library

| Module | Use it for | Example |
|---|---|---|
| `math` | maths functions and constants | `math.sqrt(2)`, `math.pi` |
| `random` | random numbers | `random.randint(1, 6)` |
| `datetime` | dates and times | `datetime.date(2026, 12, 29)` |
| `collections` | extra containers | `Counter`, `defaultdict`, `deque` |
| `itertools` | tools for loops | `itertools.combinations` |
| `os`, `sys` | the operating system and the interpreter | `sys.version` |
| `pathlib`, `json`, `csv` | files (topic 10) | `Path("a.txt")` |
| `importlib` | import a module from a name in a string | `importlib.import_module("math")` |

### `collections.Counter`

`Counter` counts things:

```python
from collections import Counter

counts = Counter("banana")
print(counts["a"])            # 3
print(counts.most_common(1))  # [('a', 3)]
```

### `collections.defaultdict`

A `defaultdict` creates a default value for a missing key:

```python
from collections import defaultdict

groups = defaultdict(list)
groups["fruit"].append("apple")  # no KeyError: an empty list is created
```

### `datetime`

```python
from datetime import date, timedelta

today = date(2026, 12, 29)
print(today + timedelta(days=3))     # 2027-01-01
print((date(2027, 1, 1) - today).days)  # 3
print(today.strftime("%A"))          # Tuesday
```

### `random` with a seed

Random numbers are different every run. To get the **same** numbers every
time (for example, in tests), create a generator with a **seed**:

```python
import random

rng = random.Random(42)
print(rng.randint(1, 6))  # always the same number for seed 42
```

## Common mistakes

- **Naming a file like a standard module.** `random.py` in your folder hides
  the real `random` module.
- **Circular imports.** If `a.py` imports `b.py` and `b.py` imports `a.py`,
  one of them sees a half-loaded module. Move shared code into a third
  module.
- **Using `from module import *`.** It hides where names come from.
- **Running code at import time.** Put script code under
  `if __name__ == "__main__":`.
- **Relative imports in a script.** `from .units import x` fails when you
  run the file directly.

## Best practices

- Group imports at the top of the file: standard library first, then
  third-party packages, then your own modules. Leave a blank line between
  groups. Ruff (`ruff check`) can sort them for you.
- Prefer `import module` so the source of each name is clear.
- Keep modules focused: one topic per file.
- Look in the standard library before you write a helper yourself.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 02_intermediate/11_modules
```

## Interview questions

1. **What is the difference between a module and a package?**
   A module is a single `.py` file. A package is a folder of modules,
   usually with an `__init__.py` file.

2. **What does `if __name__ == "__main__":` do?**
   It runs the block only when the file is executed directly, not when it
   is imported by another module.

3. **How does Python find a module when you import it?**
   It searches the folders in `sys.path` in order: the script's folder,
   `PYTHONPATH`, the standard library and `site-packages`.

4. **What is a circular import, and how do you fix it?**
   Two modules import each other, so one sees the other half-loaded. Fix it
   by moving the shared code into a separate module, or by importing inside
   a function.

5. **Why should you avoid `from module import *`?**
   It pollutes the namespace, can silently overwrite names and makes it
   hard to see where a name came from.

## Summary

- A module is a `.py` file. A package is a folder with `__init__.py`.
- Use `import module`, `from module import name` or `import module as x`.
- Python searches `sys.path`. Do not shadow standard module names.
- `if __name__ == "__main__":` separates script code from importable code.
- The standard library (`math`, `random`, `datetime`, `collections`, ...)
  solves many problems for you.
