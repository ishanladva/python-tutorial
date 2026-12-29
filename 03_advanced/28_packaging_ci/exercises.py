"""Exercises for topic 28: Packaging and CI.

Replace each "pass" with your answer, then run:
    pytest 03_advanced/28_packaging_ci
"""

import json  # noqa: F401 (useful for writing TOML strings and lists)
import re  # noqa: F401 (you may need it below)
import tomllib  # noqa: F401 (you will need it below)
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

# ---------- Easy ----------


def parse_version(text: str) -> tuple[int, int, int]:
    """Parse a strict semantic version "MAJOR.MINOR.PATCH".

    Each part is a whole number without leading zeros ("0" is fine, "01" is
    not). Raise ValueError for anything else.

    Sample: parse_version("1.10.2") -> (1, 10, 2)
    """
    # Write your code here.
    pass


def bump_version(version: str, part: str) -> str:
    """Bump a semantic version.

    part is "major", "minor" or "patch". Bumping a part resets the parts
    after it to 0. Raise ValueError for an unknown part or a bad version.

    Sample: bump_version("1.4.2", "minor") -> "1.5.0"
    """
    # Write your code here.
    pass


def wheel_filename(
    name: str,
    version: str,
    python_tag: str = "py3",
    abi_tag: str = "none",
    platform_tag: str = "any",
) -> str:
    """Return the file name of a wheel.

    In the name, lowercase it and replace each run of "-", "_" and "." with
    one "_".

    Sample: wheel_filename("Hello-Tool", "0.1.0")
        -> "hello_tool-0.1.0-py3-none-any.whl"
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def is_valid_project_name(name: str) -> bool:
    """Check a project name against the packaging rules (PEP 508).

    A valid name contains only ASCII letters, digits, ".", "_" and "-", and
    starts and ends with a letter or digit.

    Sample: is_valid_project_name("hello-tool") -> True
            is_valid_project_name("-bad") -> False
    """
    # Write your code here.
    pass


def build_pyproject(
    name: str,
    version: str,
    dependencies: Sequence[str] = (),
    scripts: dict[str, str] | None = None,
    requires_python: str = ">=3.12",
) -> str:
    """Return the text of a pyproject.toml file.

    It must be valid TOML that tomllib can read, with:
        [build-system]  requires = ["setuptools>=77"]
                        build-backend = "setuptools.build_meta"
        [project]       name, version, requires-python, dependencies (a list)
        [project.scripts]  one line per script, only if scripts is given
    Raise ValueError if the name is not valid (use is_valid_project_name).
    Hint: json.dumps() writes strings and lists in a form TOML accepts.

    Sample: tomllib.loads(build_pyproject("demo", "1.0.0"))["project"]["name"]
        -> "demo"
    """
    # Write your code here.
    pass


def read_project_metadata(path: Path) -> dict[str, Any]:
    """Read the main metadata from a pyproject.toml file.

    Return {"name", "version", "requires_python", "dependencies", "scripts"}.
    Missing optional values: requires_python None, dependencies [],
    scripts {}. Raise ValueError if there is no [project] table, or no name
    or version.

    Sample: read_project_metadata(Path("pyproject.toml"))["name"] -> "demo"
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def sort_versions(versions: Iterable[str]) -> list[str]:
    """Sort semantic versions, including pre-releases, from oldest to newest.

    Format: MAJOR.MINOR.PATCH, optionally "-" and a pre-release made of
    dot-separated identifiers (letters, digits, "-"), optionally "+" and
    build metadata. Rules (semver.org):
        - Compare MAJOR, MINOR, PATCH as numbers.
        - A pre-release is older than the same version without one:
          1.0.0-rc.1 < 1.0.0.
        - Compare pre-release identifiers one by one: numeric identifiers
          as numbers, others as text; a numeric identifier is older than a
          text one; if all are equal, fewer identifiers is older.
        - Build metadata (after "+") is ignored. Keep input order for ties.
    Raise ValueError for an invalid version.

    Sample: sort_versions(["1.0.0", "1.0.0-rc.1", "1.0.0-alpha", "0.9.0"])
        -> ["0.9.0", "1.0.0-alpha", "1.0.0-rc.1", "1.0.0"]
    """
    # Write your code here.
    pass


def make_ci_workflow(
    python_versions: Sequence[str], commands: Sequence[str], name: str = "CI"
) -> str:
    """Return a GitHub Actions workflow as YAML text, exactly in this form:

        name: CI

        on:
          push:
            branches: [main]
          pull_request:

        jobs:
          test:
            runs-on: ubuntu-latest
            strategy:
              matrix:
                python-version: ["3.12", "3.13"]
            steps:
              - uses: actions/checkout@v4
              - uses: actions/setup-python@v5
                with:
                  python-version: ${{ matrix.python-version }}
              - run: pip install -r requirements-dev.txt
              - run: pytest

    (without the 8 spaces of indentation used in this docstring).
    "name" goes on the first line. Each Python version is in double quotes,
    separated by ", ". Each command becomes one "- run:" line after the
    fixed install step. The text ends with one new line.
    Raise ValueError if python_versions or commands is empty.
    """
    # Write your code here.
    pass
