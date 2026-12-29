import sys

import pytest

from tools.loader import load

ex = load(__file__)


def test_in_virtualenv_true():
    assert ex.in_virtualenv("/project/.venv", "/usr") is True


def test_in_virtualenv_false():
    assert ex.in_virtualenv("/usr", "/usr") is False


def test_in_virtualenv_defaults_to_sys():
    assert ex.in_virtualenv() is (sys.prefix != sys.base_prefix)


@pytest.mark.parametrize(
    ("info", "expected"),
    [
        ((3, 12, 4, "final", 0), "3.12.4"),
        ((3, 14, 0), "3.14.0"),
        ((2, 7, 18), "2.7.18"),
    ],
)
def test_python_version_text(info, expected):
    assert ex.python_version_text(info) == expected


def test_python_version_text_default():
    major, minor, micro = sys.version_info[:3]
    assert ex.python_version_text() == f"{major}.{minor}.{micro}"


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("Foo__Bar.baz", "foo-bar-baz"),
        ("requests", "requests"),
        ("Django", "django"),
        ("zope.interface", "zope-interface"),
        ("a-_.-b", "a-b"),
        ("typing_extensions", "typing-extensions"),
    ],
)
def test_normalize_name(name, expected):
    assert ex.normalize_name(name) == expected


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("requests >= 2.31, <3  # web", ("requests", ">=2.31,<3")),
        ("flask", ("flask", "")),
        ("flask==3.0.3", ("flask", "==3.0.3")),
        ("  rich~=13.0  ", ("rich", "~=13.0")),
        ("numpy!=1.0", ("numpy", "!=1.0")),
        ("", None),
        ("   ", None),
        ("# just a comment", None),
    ],
)
def test_parse_requirement(line, expected):
    assert ex.parse_requirement(line) == expected


def test_read_requirements(tmp_path):
    path = tmp_path / "requirements.txt"
    path.write_text(
        "# tools\nflask==3.0\n\n-r base.txt\nrich\nrequests>=2,<3 # http\n",
        encoding="utf-8",
    )
    assert ex.read_requirements(path) == [
        ("flask", "==3.0"),
        ("rich", ""),
        ("requests", ">=2,<3"),
    ]


def test_read_requirements_empty(tmp_path):
    path = tmp_path / "requirements.txt"
    path.write_text("", encoding="utf-8")
    assert ex.read_requirements(path) == []


@pytest.mark.parametrize(
    ("text", "expected"),
    [("1.10.2", (1, 10, 2)), ("3.12", (3, 12)), ("7", (7,)), ("0.0.1", (0, 0, 1))],
)
def test_parse_version(text, expected):
    assert ex.parse_version(text) == expected


@pytest.mark.parametrize("text", ["", "1..2", "1.a", "v1.0", "1.0-beta", "1.2."])
def test_parse_version_invalid(text):
    with pytest.raises(ValueError):
        ex.parse_version(text)


@pytest.mark.parametrize(
    ("version", "specifier", "expected"),
    [
        ("1.10", ">=1.9,<2", True),
        ("1.9", ">=1.10", False),
        ("2.0", ">=1.9,<2", False),
        ("1.2", "==1.2.0", True),
        ("1.2.1", "==1.2", False),
        ("1.2.1", "!=1.2", True),
        ("3.0", ">2.9.9", True),
        ("3.0", "<=3", True),
        ("3.0", "<3", False),
        ("5.0", "", True),
        ("1.5", " >= 1.0 , < 2.0 ", True),
    ],
)
def test_satisfies(version, specifier, expected):
    assert ex.satisfies(version, specifier) is expected


def test_satisfies_unknown_operator():
    with pytest.raises(ValueError):
        ex.satisfies("1.0", "=>1.0")


PYPROJECT = """
[project]
name = "demo"
dependencies = ["requests>=2.31", "rich"]

[project.optional-dependencies]
dev = ["pytest", "ruff"]
"""


def test_read_dependencies(tmp_path):
    path = tmp_path / "pyproject.toml"
    path.write_text(PYPROJECT, encoding="utf-8")
    assert ex.read_dependencies(path) == ["requests>=2.31", "rich"]


def test_read_dependencies_group(tmp_path):
    path = tmp_path / "pyproject.toml"
    path.write_text(PYPROJECT, encoding="utf-8")
    assert ex.read_dependencies(path, "dev") == ["pytest", "ruff"]


def test_read_dependencies_missing_group(tmp_path):
    path = tmp_path / "pyproject.toml"
    path.write_text(PYPROJECT, encoding="utf-8")
    assert ex.read_dependencies(path, "docs") == []


@pytest.mark.parametrize(
    "text", ["", "[tool.ruff]\nline-length = 88\n", '[project]\nname = "x"\n']
)
def test_read_dependencies_missing_sections(tmp_path, text):
    path = tmp_path / "pyproject.toml"
    path.write_text(text, encoding="utf-8")
    assert ex.read_dependencies(path) == []
    assert ex.read_dependencies(path, "dev") == []
