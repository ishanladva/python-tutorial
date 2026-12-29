"""Solutions for topic 28: Packaging and CI.

Try the exercises yourself before you read these.
"""

import json
import re
import tomllib
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

# A number without leading zeros: "0", or a digit 1-9 followed by digits.
NUMBER = r"(?:0|[1-9]\d*)"
IDENTIFIER = r"[0-9A-Za-z-]+"
VERSION_RE = re.compile(rf"({NUMBER})\.({NUMBER})\.({NUMBER})")
SEMVER_RE = re.compile(
    rf"({NUMBER})\.({NUMBER})\.({NUMBER})"
    rf"(?:-({IDENTIFIER}(?:\.{IDENTIFIER})*))?"
    rf"(?:\+({IDENTIFIER}(?:\.{IDENTIFIER})*))?"
)
NAME_RE = re.compile(r"[A-Z0-9]|[A-Z0-9][A-Z0-9._-]*[A-Z0-9]", re.IGNORECASE)

# ---------- Easy ----------


def parse_version(text: str) -> tuple[int, int, int]:
    """Parse a strict semantic version "MAJOR.MINOR.PATCH"."""
    match = VERSION_RE.fullmatch(text)
    if match is None:
        raise ValueError(f"invalid version: {text!r}")
    major, minor, patch = (int(part) for part in match.groups())
    return major, minor, patch


def bump_version(version: str, part: str) -> str:
    """Bump a semantic version."""
    major, minor, patch = parse_version(version)
    match part:
        case "major":
            return f"{major + 1}.0.0"
        case "minor":
            return f"{major}.{minor + 1}.0"
        case "patch":
            return f"{major}.{minor}.{patch + 1}"
    raise ValueError(f"unknown part: {part!r}")


def wheel_filename(
    name: str,
    version: str,
    python_tag: str = "py3",
    abi_tag: str = "none",
    platform_tag: str = "any",
) -> str:
    """Return the file name of a wheel."""
    distribution = re.sub(r"[-_.]+", "_", name).lower()
    return f"{distribution}-{version}-{python_tag}-{abi_tag}-{platform_tag}.whl"


# ---------- Medium ----------


def is_valid_project_name(name: str) -> bool:
    """Check a project name against the packaging rules (PEP 508)."""
    # fullmatch() must match the whole string, not just its beginning.
    return name.isascii() and NAME_RE.fullmatch(name) is not None


def build_pyproject(
    name: str,
    version: str,
    dependencies: Sequence[str] = (),
    scripts: dict[str, str] | None = None,
    requires_python: str = ">=3.12",
) -> str:
    """Return the text of a pyproject.toml file."""
    if not is_valid_project_name(name):
        raise ValueError(f"invalid project name: {name!r}")
    # json.dumps writes "quoted strings" and ["lists"] that are valid TOML.
    lines = [
        "[build-system]",
        'requires = ["setuptools>=77"]',
        'build-backend = "setuptools.build_meta"',
        "",
        "[project]",
        f"name = {json.dumps(name)}",
        f"version = {json.dumps(version)}",
        f"requires-python = {json.dumps(requires_python)}",
        f"dependencies = {json.dumps(list(dependencies))}",
    ]
    if scripts:
        lines += ["", "[project.scripts]"]
        lines += [
            f"{json.dumps(cmd)} = {json.dumps(target)}"
            for cmd, target in scripts.items()
        ]
    return "\n".join(lines) + "\n"


def read_project_metadata(path: Path) -> dict[str, Any]:
    """Read the main metadata from a pyproject.toml file."""
    with open(path, "rb") as file:
        data = tomllib.load(file)
    project = data.get("project")
    if (
        not isinstance(project, dict)
        or "name" not in project
        or "version" not in project
    ):
        raise ValueError("pyproject.toml needs a [project] table with name and version")
    return {
        "name": project["name"],
        "version": project["version"],
        "requires_python": project.get("requires-python"),
        "dependencies": project.get("dependencies", []),
        "scripts": project.get("scripts", {}),
    }


# ---------- Hard ----------


def identifier_key(identifier: str) -> tuple[int, int, str]:
    """Numeric identifiers sort before text ones, and by value."""
    if identifier.isdigit():
        return (0, int(identifier), "")
    return (1, 0, identifier)


def version_key(version: str) -> tuple[Any, ...]:
    """Return a sort key that follows the semver precedence rules."""
    match = SEMVER_RE.fullmatch(version)
    if match is None:
        raise ValueError(f"invalid version: {version!r}")
    major, minor, patch, pre, _build = match.groups()
    core = (int(major), int(minor), int(patch))
    if pre is None:
        # (1,) sorts after (0, ...): a final release beats any pre-release.
        return (core, (1,))
    # Tuples compare item by item, and a shorter tuple is smaller when it is
    # a prefix of a longer one: exactly the semver rule.
    return (core, (0, tuple(identifier_key(i) for i in pre.split("."))))


def sort_versions(versions: Iterable[str]) -> list[str]:
    """Sort semantic versions, including pre-releases."""
    return sorted(versions, key=version_key)  # sorted() is stable


def make_ci_workflow(
    python_versions: Sequence[str], commands: Sequence[str], name: str = "CI"
) -> str:
    """Return a GitHub Actions workflow as YAML text."""
    if not python_versions or not commands:
        raise ValueError("need at least one Python version and one command")
    matrix = ", ".join(f'"{version}"' for version in python_versions)
    lines = [
        f"name: {name}",
        "",
        "on:",
        "  push:",
        "    branches: [main]",
        "  pull_request:",
        "",
        "jobs:",
        "  test:",
        "    runs-on: ubuntu-latest",
        "    strategy:",
        "      matrix:",
        f"        python-version: [{matrix}]",
        "    steps:",
        "      - uses: actions/checkout@v4",
        "      - uses: actions/setup-python@v5",
        "        with:",
        "          python-version: ${{ matrix.python-version }}",
        "      - run: pip install -r requirements-dev.txt",
    ]
    lines += [f"      - run: {command}" for command in commands]
    return "\n".join(lines) + "\n"
