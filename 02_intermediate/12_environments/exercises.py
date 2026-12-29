"""Exercises for topic 12: Environments.

Replace each "pass" with your answer, then run:
    pytest 02_intermediate/12_environments
"""

import sys  # noqa: F401 (you will need it below)
import tomllib  # noqa: F401 (you will need it below)

# ---------- Easy ----------


def in_virtualenv(prefix=None, base_prefix=None):
    """Return True if Python runs inside a virtual environment.

    If prefix or base_prefix is None, use sys.prefix or sys.base_prefix.

    Input: two optional folder paths as strings.
    Output: True if the two prefixes are different, otherwise False.
    Sample: in_virtualenv("/p/.venv", "/usr") -> True
    """
    # Write your code here.
    pass


def python_version_text(version_info=None):
    """Return a Python version as text, such as "3.12.4".

    If version_info is None, use sys.version_info.

    Input: an optional tuple that starts with (major, minor, micro, ...).
    Output: the string "major.minor.micro".
    Sample: python_version_text((3, 12, 4, "final", 0)) -> "3.12.4"
    """
    # Write your code here.
    pass


def normalize_name(name):
    """Normalise a package name, as PyPI does.

    Make it lowercase, and replace every run of "-", "_" and "." with a
    single "-".

    Input: a package name.
    Output: the normalised name.
    Sample: normalize_name("Foo__Bar.baz") -> "foo-bar-baz"
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def parse_requirement(line):
    """Split one requirements.txt line into a name and a version specifier.

    Ignore everything after "#". Blank lines and comment lines give None.
    The name ends at the first character that is one of < > = ! ~ or a
    space. Remove all spaces from the specifier.

    Input: one line of text.
    Output: a tuple (name, specifier), or None.
    Sample: parse_requirement("requests >= 2.31, <3  # web")
                -> ("requests", ">=2.31,<3")
            parse_requirement("flask") -> ("flask", "")
    """
    # Write your code here.
    pass


def read_requirements(path):
    """Read a requirements.txt file.

    Skip blank lines, comments and option lines that start with "-"
    (such as "-r other.txt").

    Input: the path of the file.
    Output: a list of (name, specifier) tuples, in file order.
    Sample: a file with "flask==3.0\\n# c\\nrich\\n" gives
        [("flask", "==3.0"), ("rich", "")]
    """
    # Write your code here.
    pass


def parse_version(text):
    """Turn a version string into a tuple of whole numbers.

    Raise ValueError if any part is empty or not made of digits.

    Input: a string such as "1.10.2".
    Output: a tuple such as (1, 10, 2).
    Sample: parse_version("3.12") -> (3, 12)
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def satisfies(version, specifier):
    """Check whether a version matches a specifier.

    The specifier has zero or more rules separated by commas, such as
    ">=1.2,<2.0". Each rule is one of ==, !=, >=, <=, >, < followed by a
    version. All rules must match. An empty specifier matches everything.
    Before comparing, pad the shorter version with zeros, so "1.2" equals
    "1.2.0". Raise ValueError for any other operator.

    Input: a version string and a specifier string.
    Output: True or False.
    Sample: satisfies("1.10", ">=1.9,<2") -> True
    """
    # Write your code here.
    pass


def read_dependencies(path, group=None):
    """Read dependencies from a pyproject.toml file. Use tomllib.

    With group=None, return [project] dependencies. Otherwise return the
    list for that group in [project.optional-dependencies].
    Return [] if the section, key or group does not exist.

    Input: the path of a pyproject.toml file and an optional group name.
    Output: a list of requirement strings.
    Sample: read_dependencies("pyproject.toml") -> ["requests>=2.31"]
    """
    # Write your code here.
    pass
