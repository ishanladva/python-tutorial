# 28 Packaging and CI

## What it is

- **Packaging** turns your code into a **distribution**: a file that other
  people can install with `pip install your-tool`.
- **Continuous integration (CI)** runs your checks (lint, type checks,
  tests, builds) automatically on every push and pull request, on a server.
  **GitHub Actions** is GitHub's CI service.

## Why it matters

A package can be installed, versioned and reused in many projects, and its
command-line tools appear on the user's `PATH`. CI catches mistakes before
they reach the main branch, on every Python version and operating system you
support. This repository itself uses both: see `pyproject.toml` and
`.github/workflows/ci.yml`.

## Project layout

The recommended **src layout** keeps the importable code in `src/`:

```text
hello-tool/
├── pyproject.toml
├── README.md
├── LICENSE
├── src/
│   └── hello_tool/
│       ├── __init__.py
│       └── cli.py
└── tests/
    └── test_cli.py
```

With the src layout, tests run against the **installed** package, not
against loose files that happen to be next to them. This catches packaging
mistakes early.

The **distribution name** (`hello-tool`, what you `pip install`) and the
**import name** (`hello_tool`, what you `import`) may differ. Import names
cannot contain `-`.

## `pyproject.toml`

```toml
[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "hello-tool"
version = "0.1.0"
description = "Say hello from the terminal."
readme = "README.md"
license = "MIT"
requires-python = ">=3.12"
authors = [{ name = "Ana Lee" }]
dependencies = []

[project.optional-dependencies]
dev = ["pytest", "ruff", "mypy"]

[project.scripts]
hello = "hello_tool.cli:main"

[project.urls]
Homepage = "https://github.com/example/hello-tool"
```

- `[build-system]` tells pip which **build backend** creates the package.
  setuptools, hatchling, flit-core and poetry-core are common choices.
- `[project]` holds the metadata (PEP 621). `dependencies` lists what your
  package needs at runtime, with version ranges (topic 12).
- `[project.scripts]` creates **entry points**: `hello = "hello_tool.cli:main"`
  installs a `hello` command that calls `main()` in `hello_tool/cli.py`.
  `main()` should return an exit code (`0` for success).

## Versions

Most projects use **semantic versioning** (SemVer): `MAJOR.MINOR.PATCH`.

| Change | Bump | Example |
|---|---|---|
| bug fix, nothing else changes | PATCH | 1.4.2 -> 1.4.3 |
| new feature, old code still works | MINOR | 1.4.2 -> 1.5.0 |
| breaking change | MAJOR | 1.4.2 -> 2.0.0 |

**Pre-releases** come before the final release: `1.0.0-alpha < 1.0.0-beta
< 1.0.0-rc.1 < 1.0.0`. (Python's own version rules, PEP 440, write them as
`1.0.0a1`, `1.0.0b1`, `1.0.0rc1`.)

## Building

```bash
python -m pip install build
python -m build
```

This creates two files in `dist/`:

- a **source distribution** (sdist): `hello_tool-0.1.0.tar.gz`, the source
  code plus metadata;
- a **wheel**: `hello_tool-0.1.0-py3-none-any.whl`, a ready-to-install zip
  file. Its name says: distribution, version, Python tag, ABI tag,
  platform tag. `py3-none-any` means "pure Python 3, any platform".

## Installing

```bash
pip install dist/hello_tool-0.1.0-py3-none-any.whl   # a built wheel
pip install .                                        # build and install from source
pip install -e ".[dev]"                              # editable, with dev extras
```

An **editable install** links to your source folder, so code changes take
effect without reinstalling. Use it while developing.

## Publishing

1. Check the files: `python -m pip install twine && twine check dist/*`.
2. Try **TestPyPI** first (a practice copy of PyPI).
3. Upload to **PyPI**: `twine upload dist/*`, or better, use **trusted
   publishing** from GitHub Actions, which needs no stored password or token.

Never commit API tokens. Store them as CI **secrets** if you must use them.

## GitHub Actions

A **workflow** is a YAML file in `.github/workflows/`. It has:

- **triggers** (`on:`): when to run, for example on `push` to `main` and on
  every `pull_request`;
- **jobs**: groups of steps that run on a fresh virtual machine
  (`runs-on: ubuntu-latest`);
- **steps**: actions (`uses:`) or shell commands (`run:`);
- a **matrix**: run the same job for several Python versions or operating
  systems.

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest]
        python-version: ["3.12", "3.13", "3.14"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: pip install -e ".[dev]"
      - run: ruff check .
      - run: mypy src
      - run: pytest
```

`${{ ... }}` inserts a value, here from the matrix. A pull request shows a
green tick only when every job passes.

### Good CI habits

- Run exactly the commands developers run locally.
- Pin tool versions so CI does not break when a tool releases a new version.
- Keep CI fast: cache dependencies and run quick checks first.
- Protect the main branch: require CI to pass before merging.
- Add a separate workflow that builds and publishes on a version tag.

## Common mistakes

- **Forgetting dependencies** in `pyproject.toml`. It works on your machine
  because the package happens to be installed there.
- **A flat layout that hides packaging bugs.** Tests import local files
  instead of the installed package.
- **Re-using a version number.** PyPI rejects uploads of a version that
  already exists. Bump the version for every release.
- **Committing `dist/`, `build/` or `*.egg-info/`.** Add them to
  `.gitignore`.
- **Secrets in workflow files.** Use GitHub secrets or trusted publishing.
- **CI that only runs on one Python version** while you claim support for
  several.

## Best practices

- Use the src layout and `pyproject.toml`.
- Follow semantic versioning and keep a `CHANGELOG.md`.
- Provide a `main()` entry point that returns an exit code.
- Test the built package (install the wheel, run the command).
- Run lint, type checks and tests in CI on every pull request, across the
  Python versions you support.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 03_advanced/28_packaging_ci
```

## Interview questions

1. **What is the difference between an sdist and a wheel?**
   An sdist is a source archive that must be built on install. A wheel is a
   pre-built archive that pip can install directly, which is faster and
   needs no build tools.

2. **What does `[project.scripts]` do?**
   It declares console entry points. On install, pip creates a command (for
   example `hello`) that calls the given function (`hello_tool.cli:main`).

3. **What is semantic versioning?**
   `MAJOR.MINOR.PATCH`: bump MAJOR for breaking changes, MINOR for new
   backward-compatible features and PATCH for backward-compatible bug fixes.

4. **Why use the src layout?**
   It forces tests and tools to use the installed package, so missing files
   or wrong package configuration are caught before release.

5. **What is a CI matrix?**
   A way to run the same job with different parameters, such as several
   Python versions and operating systems, in parallel.

## Summary

- `pyproject.toml` describes the build system, metadata, dependencies and
  entry points.
- `python -m build` creates an sdist and a wheel; `pip install -e .` installs
  for development.
- Use semantic versioning; publish to TestPyPI, then PyPI.
- GitHub Actions workflows run lint, type checks and tests on every change,
  across a matrix of versions.
