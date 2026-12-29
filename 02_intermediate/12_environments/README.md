# 12 Environments

## What it is

A **virtual environment** is a private folder with its own Python and its
own installed packages. A **package manager** such as `pip` downloads and
installs packages from the **Python Package Index** (PyPI), the public store
of Python packages. `pyproject.toml` is the standard file that describes a
project: its name, version and the packages it needs (its
**dependencies**).

## Why it matters

Different projects need different packages, and sometimes different
versions of the same package. Without virtual environments, every project
shares one global set of packages, and installing something for one project
can break another. Environments keep projects separate and make them easy
to reproduce on another computer.

## Creating and using a virtual environment

```bash
python -m venv .venv               # create it in a folder called .venv
source .venv/bin/activate          # macOS and Linux
.venv\Scripts\activate             # Windows
python -m pip install requests     # install a package into .venv
deactivate                         # leave the environment
```

When an environment is active, its name appears in your prompt, and
`python` and `pip` point inside `.venv`.

Rules:

- Create one environment per project, inside the project folder.
- Never commit `.venv` to git. Add it to `.gitignore`.
- You can always delete `.venv` and create it again.

You can check from Python whether an environment is active:

```python
import sys

print(sys.prefix)        # the active environment
print(sys.base_prefix)   # the Python it was created from
print(sys.prefix != sys.base_prefix)  # True inside a virtual environment
```

## Using `pip`

| Command | What it does |
|---|---|
| `python -m pip install requests` | install the latest version |
| `python -m pip install "requests==2.32.3"` | install an exact version |
| `python -m pip install -U requests` | upgrade |
| `python -m pip uninstall requests` | remove |
| `python -m pip list` | show installed packages |
| `python -m pip show requests` | details about one package |
| `python -m pip freeze > requirements.txt` | save exact versions |
| `python -m pip install -r requirements.txt` | install from a file |

Use `python -m pip` instead of `pip`. It makes sure you use the `pip` that
belongs to the current `python`.

## Version specifiers

A **version specifier** limits which versions are allowed:

| Specifier | Meaning |
|---|---|
| `==2.1.0` | exactly 2.1.0 |
| `!=2.1.0` | anything except 2.1.0 |
| `>=2.1` | 2.1 or newer |
| `<3` | older than 3 |
| `>=2.1,<3` | both rules (comma means "and") |
| `~=2.1` | compatible release: `>=2.1,<3.0` |

Versions are compared number by number, not as text: `1.10` is newer than
`1.9`.

## `requirements.txt`

A simple list of packages, one per line:

```text
# web
requests>=2.31,<3
flask==3.0.3
```

Lines that start with `#` are comments. Applications often **pin** exact
versions (`==`) so every install is the same.

## `pyproject.toml`

`pyproject.toml` is written in **TOML**, a simple configuration format.

```toml
[project]
name = "weather-app"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "requests>=2.31,<3",
]

[project.optional-dependencies]
dev = ["pytest", "ruff"]

[project.scripts]
weather = "weather_app.cli:main"
```

- `[project]` holds the metadata and the dependencies.
- `[project.optional-dependencies]` lists extra groups, installed with
  `pip install ".[dev]"`.
- `[project.scripts]` creates terminal commands (topic 28).
- Tools such as `pytest` and `ruff` also read their settings from
  `[tool.<name>]` sections. Look at this repository's `pyproject.toml`.

Python can read TOML with the standard `tomllib` module:

```python
import tomllib

with open("pyproject.toml", "rb") as file:   # tomllib needs binary mode
    config = tomllib.load(file)
print(config["project"]["name"])
```

## Libraries and applications

- A **library** (used by other code) should allow a range of versions:
  `requests>=2.31,<3`. Exact pins would clash with other libraries.
- An **application** (run by people) should pin exact versions in a lock
  file or `requirements.txt`, so every install is identical.

## Other tools

You will see these tools in many projects. They all build on the same ideas:

- **uv**: a very fast replacement for `pip` and `venv`.
- **pipx**: installs command-line tools, each in its own environment.
- **Poetry**, **PDM**, **Hatch**: project managers with lock files.

## Common mistakes

- **Installing into the global Python.** Always activate the environment
  first, or use `.venv/bin/python -m pip`.
- **Committing `.venv`.** It is large and only works on your computer.
- **Using `pip` from a different Python.** Use `python -m pip`.
- **Forgetting to save dependencies.** Add every package you import to
  `pyproject.toml` or `requirements.txt`.
- **Comparing versions as strings.** `"1.10" < "1.9"` is `True` for strings.
  Compare numbers instead.

## Best practices

- One virtual environment per project, named `.venv`.
- Describe the project in `pyproject.toml`.
- Pin exact versions for applications and for development tools.
- Prefer versions that have been public for a few days. Brand-new releases
  are where most supply-chain attacks and bad releases are caught.
- Re-create the environment from scratch from time to time, to check that
  your dependency list is complete.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 02_intermediate/12_environments
```

## Interview questions

1. **Why use a virtual environment?**
   To isolate each project's packages and versions, so projects do not
   break each other and can be reproduced elsewhere.

2. **Why run `python -m pip` instead of `pip`?**
   It guarantees that `pip` installs into the same interpreter that
   `python` runs, which avoids installing into the wrong environment.

3. **What is the difference between `requirements.txt` and
   `pyproject.toml`?**
   `requirements.txt` is a plain list of packages to install, often pinned.
   `pyproject.toml` is the standard project file. It holds metadata,
   dependencies, build settings and tool configuration.

4. **What does `~=2.1` mean?**
   A compatible release: version 2.1 or newer, but lower than 3.0.

5. **How can code tell whether it runs inside a virtual environment?**
   `sys.prefix != sys.base_prefix` is `True` inside a virtual environment.

## Summary

- `python -m venv .venv` creates an environment. Activate it before you
  install anything.
- `python -m pip install` installs packages from PyPI.
- Version specifiers like `>=2.1,<3` control which versions are allowed.
- `pyproject.toml` describes a project. `tomllib` can read it.
- Pin versions for applications, use ranges for libraries.
