"""Solutions for topic 12: Environments.

Try the exercises yourself before you read these.
"""

import sys
import tomllib

# ---------- Easy ----------


def in_virtualenv(prefix=None, base_prefix=None):
    """Return True if Python runs inside a virtual environment."""
    if prefix is None:
        prefix = sys.prefix
    if base_prefix is None:
        base_prefix = sys.base_prefix
    return prefix != base_prefix


def python_version_text(version_info=None):
    """Return a Python version as text, such as "3.12.4"."""
    if version_info is None:
        version_info = sys.version_info
    major, minor, micro = version_info[0], version_info[1], version_info[2]
    return f"{major}.{minor}.{micro}"


def normalize_name(name):
    """Normalise a package name, as PyPI does."""
    result = ""
    for char in name.lower():
        if char in "-_.":
            # Add one "-" for the whole run of separators.
            if not result.endswith("-"):
                result += "-"
        else:
            result += char
    return result


# ---------- Medium ----------


def parse_requirement(line):
    """Split one requirements.txt line into a name and a specifier."""
    line = line.split("#", 1)[0].strip()
    if not line:
        return None
    end = len(line)
    for index, char in enumerate(line):
        if char in "<>=!~ ":
            end = index
            break
    name = line[:end]
    specifier = line[end:].replace(" ", "")
    return name, specifier


def read_requirements(path):
    """Read a requirements.txt file."""
    requirements = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.strip().startswith("-"):
                continue  # pip options such as -r or -e
            requirement = parse_requirement(line)
            if requirement is not None:
                requirements.append(requirement)
    return requirements


def parse_version(text):
    """Turn a version string into a tuple of whole numbers."""
    numbers = []
    for part in text.split("."):
        if not part.isdigit():
            raise ValueError(f"Invalid version: {text}")
        numbers.append(int(part))
    return tuple(numbers)


# ---------- Hard ----------

OPERATORS = ["==", "!=", ">=", "<=", ">", "<"]  # two-character ones first


def pad(first, second):
    """Return both tuples padded with zeros to the same length."""
    length = max(len(first), len(second))
    return (
        first + (0,) * (length - len(first)),
        second + (0,) * (length - len(second)),
    )


def satisfies(version, specifier):
    """Check whether a version matches a specifier."""
    current = parse_version(version)
    for rule in specifier.replace(" ", "").split(","):
        if not rule:
            continue
        for operator in OPERATORS:
            if rule.startswith(operator):
                break
        else:
            raise ValueError(f"Unknown operator in {rule}")
        left, right = pad(current, parse_version(rule[len(operator) :]))
        match operator:
            case "==":
                ok = left == right
            case "!=":
                ok = left != right
            case ">=":
                ok = left >= right
            case "<=":
                ok = left <= right
            case ">":
                ok = left > right
            case _:
                ok = left < right
        if not ok:
            return False
    return True


def read_dependencies(path, group=None):
    """Read dependencies from a pyproject.toml file."""
    with open(path, "rb") as file:
        project = tomllib.load(file).get("project", {})
    if group is None:
        return project.get("dependencies", [])
    return project.get("optional-dependencies", {}).get(group, [])
