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

Check style with [Ruff](https://docs.astral.sh/ruff/):

```bash
ruff check .
ruff format .
```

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

### Level 2: Intermediate (coming soon)

Modules, environments, OOP, comprehensions, functional tools, iterators and
generators, decorators and context managers, type hints, testing and logging,
APIs. See [02_intermediate](02_intermediate/README.md).

**Project:** expense tracker with tests.

### Level 3: Advanced (coming soon)

Concurrency, async, internals, performance, metaprogramming, design patterns,
databases, packaging and CI. See [03_advanced](03_advanced/README.md).

**Project:** async API client packaged as a tool.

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
└── tools/                       # helper code for the tests
```

## Progress

- [x] Repository, licence and `.gitignore`
- [x] Beginner topics and project
- [ ] Intermediate topics and project
- [ ] Advanced topics and project
- [x] GitHub Actions for lint and tests

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md)
first.
