# Python Learning

Learn Python from your first line of code to advanced topics. Each topic has
a short lesson, runnable examples, practice questions, tests and solutions.

- **Who it is for:** self-learners, from first-time programmers to experienced
  developers.
- **Python version:** 3.12 or newer.
- **Cost:** free and open source under the [MIT licence](LICENSE).

## How to use this repository

1. Pick a topic, starting with [01 Setup](01_beginner/01_setup/README.md).
2. Read the topic's `README.md`.
3. Run `examples.py` and change things to see what happens.
4. Open `exercises.py` and write your answers.
5. Run the tests to check your work.
6. Compare your answers with the files in `solutions/` **after** you try.

## Getting started

```bash
git clone <your-fork-url> python-learning
cd python-learning
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
```

Run the tests for one topic:

```bash
pytest 01_beginner/05_loops
```

The tests check **your** file, `exercises.py`. They fail until you finish the
exercises. That is normal. Each passing test means one more correct answer.

To check the official solutions instead, set `USE_SOLUTIONS=1`:

```bash
USE_SOLUTIONS=1 pytest 01_beginner/05_loops      # macOS and Linux
$env:USE_SOLUTIONS=1; pytest 01_beginner/05_loops # Windows PowerShell
```

Check style with [Ruff](https://docs.astral.sh/ruff/), and types (from
topic 18 onwards) with [mypy](https://mypy-lang.org/):

```bash
ruff check .
ruff format .
mypy 02_intermediate/18_type_hints/exercises.py
```

No test needs the internet: the API tests start a small local web server.

## Curriculum

### Level 1: Beginner

| No. | Topic | Covers |
|---|---|---|
| 01 | [Setup](01_beginner/01_setup/README.md) | Installing Python, editor, running a script |
| 02 | [Basics](01_beginner/02_basics/README.md) | Variables, data types, input and output |
| 03 | [Operators](01_beginner/03_operators/README.md) | Arithmetic, comparison, logical |
| 04 | [Conditions](01_beginner/04_conditions/README.md) | `if`, `elif`, `else`, `match` |
| 05 | [Loops](01_beginner/05_loops/README.md) | `for`, `while`, `break`, `continue` |
| 06 | [Strings](01_beginner/06_strings/README.md) | Indexing, slicing, methods, f-strings |
| 07 | [Collections](01_beginner/07_collections/README.md) | List, tuple, set, dictionary |
| 08 | [Functions](01_beginner/08_functions/README.md) | Arguments, return values, scope |
| 09 | [Errors](01_beginner/09_errors/README.md) | `try`, `except`, `finally`, raising errors |
| 10 | [Files](01_beginner/10_files/README.md) | Reading, writing, `pathlib`, CSV, JSON |

**Project:** [command-line to-do app](projects/01_todo_app/README.md).

### Level 2: Intermediate

| No. | Topic | Covers |
|---|---|---|
| 11 | [Modules](02_intermediate/11_modules/README.md) | Imports, packages, standard library |
| 12 | [Environments](02_intermediate/12_environments/README.md) | `venv`, `pip`, `pyproject.toml` |
| 13 | [OOP](02_intermediate/13_oop/README.md) | Classes, inheritance, composition, dataclasses |
| 14 | [Comprehensions](02_intermediate/14_comprehensions/README.md) | List, set, dictionary |
| 15 | [Functional tools](02_intermediate/15_functional_tools/README.md) | `lambda`, `map`, `filter`, `sorted` |
| 16 | [Iterators and generators](02_intermediate/16_iterators_generators/README.md) | `yield`, lazy evaluation |
| 17 | [Decorators and context managers](02_intermediate/17_decorators_context_managers/README.md) | `@`, `with` |
| 18 | [Type hints](02_intermediate/18_type_hints/README.md) | Annotations, static checking |
| 19 | [Testing and logging](02_intermediate/19_testing_logging/README.md) | `pytest`, fixtures, `logging` |
| 20 | [APIs](02_intermediate/20_apis/README.md) | HTTP requests, JSON responses |

**Project:** [expense tracker with tests](projects/02_expense_tracker/README.md).

### Level 3: Advanced

| No. | Topic | Covers |
|---|---|---|
| 21 | [Concurrency](03_advanced/21_concurrency/README.md) | Threads, processes, the GIL |
| 22 | [Async](03_advanced/22_async/README.md) | `async`, `await`, `asyncio` |
| 23 | [Internals](03_advanced/23_internals/README.md) | Memory, references, data model |
| 24 | [Performance](03_advanced/24_performance/README.md) | Profiling, `timeit`, caching |
| 25 | [Metaprogramming](03_advanced/25_metaprogramming/README.md) | Descriptors, metaclasses |
| 26 | [Design patterns](03_advanced/26_design_patterns/README.md) | Common patterns in a Python style |
| 27 | [Databases](03_advanced/27_databases/README.md) | `sqlite3`, parameterised queries |
| 28 | [Packaging and CI](03_advanced/28_packaging_ci/README.md) | Building a package, GitHub Actions |

**Project:** [async API client packaged as a tool](projects/03_async_api_client/README.md).

## Repository structure

```text
python-learning/
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml
├── requirements-dev.txt
├── 01_beginner/
│   └── 05_loops/
│       ├── README.md            # the lesson
│       ├── examples.py          # code you can run
│       ├── exercises.py         # your answers go here
│       ├── test_loops.py        # tests for your answers
│       └── solutions/
│           └── solutions.py     # official answers
├── 02_intermediate/
├── 03_advanced/
├── projects/
│   ├── 01_todo_app/
│   ├── 02_expense_tracker/
│   └── 03_async_api_client/     # an installable package with its own pyproject.toml
└── tools/                       # helper code for the tests and CI
```

## Progress

- [x] Repository, licence and `.gitignore`
- [x] Beginner topics and project
- [x] Intermediate topics and project
- [x] Advanced topics and project
- [x] GitHub Actions for lint, type checks, tests and packaging

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md)
first.
