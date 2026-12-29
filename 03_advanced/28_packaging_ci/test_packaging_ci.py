import tomllib

import pytest

from tools.loader import load

ex = load(__file__)


# ---------- parse_version ----------


@pytest.mark.parametrize(
    ("text", "expected"),
    [("1.10.2", (1, 10, 2)), ("0.0.0", (0, 0, 0)), ("10.20.30", (10, 20, 30))],
)
def test_parse_version(text, expected):
    assert ex.parse_version(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "",
        "1.2",
        "1.2.3.4",
        "01.2.3",
        "1.02.3",
        "1.2.x",
        "v1.2.3",
        "1.2.3-rc.1",
        " 1.2.3",
    ],
)
def test_parse_version_invalid(text):
    with pytest.raises(ValueError):
        ex.parse_version(text)


# ---------- bump_version ----------


@pytest.mark.parametrize(
    ("version", "part", "expected"),
    [
        ("1.4.2", "patch", "1.4.3"),
        ("1.4.2", "minor", "1.5.0"),
        ("1.4.2", "major", "2.0.0"),
        ("0.9.9", "patch", "0.9.10"),
        ("0.0.0", "major", "1.0.0"),
    ],
)
def test_bump_version(version, part, expected):
    assert ex.bump_version(version, part) == expected


@pytest.mark.parametrize(("version", "part"), [("1.2.3", "build"), ("1.2", "patch")])
def test_bump_version_invalid(version, part):
    with pytest.raises(ValueError):
        ex.bump_version(version, part)


# ---------- wheel_filename ----------


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("Hello-Tool", "0.1.0"), "hello_tool-0.1.0-py3-none-any.whl"),
        (("my.cool__pkg", "2.0.0"), "my_cool_pkg-2.0.0-py3-none-any.whl"),
        (
            ("numpy", "2.1.0", "cp312", "cp312", "win_amd64"),
            "numpy-2.1.0-cp312-cp312-win_amd64.whl",
        ),
    ],
)
def test_wheel_filename(args, expected):
    assert ex.wheel_filename(*args) == expected


# ---------- is_valid_project_name ----------


@pytest.mark.parametrize(
    "name", ["hello-tool", "a", "A1", "zope.interface", "my_pkg2", "X-Y_Z.9"]
)
def test_is_valid_project_name_true(name):
    assert ex.is_valid_project_name(name) is True


@pytest.mark.parametrize(
    "name", ["", "-bad", "bad-", ".x", "has space", "nä", "a/b", "x!"]
)
def test_is_valid_project_name_false(name):
    assert ex.is_valid_project_name(name) is False


# ---------- build_pyproject ----------


def test_build_pyproject_minimal():
    data = tomllib.loads(ex.build_pyproject("demo", "1.0.0"))
    assert data["build-system"] == {
        "requires": ["setuptools>=77"],
        "build-backend": "setuptools.build_meta",
    }
    assert data["project"] == {
        "name": "demo",
        "version": "1.0.0",
        "requires-python": ">=3.12",
        "dependencies": [],
    }


def test_build_pyproject_full():
    text = ex.build_pyproject(
        "hello-tool",
        "0.2.0",
        dependencies=["requests>=2.31,<3", 'tomli; python_version < "3.11"'],
        scripts={"hello": "hello_tool.cli:main"},
        requires_python=">=3.13",
    )
    project = tomllib.loads(text)["project"]
    assert project["dependencies"] == [
        "requests>=2.31,<3",
        'tomli; python_version < "3.11"',
    ]
    assert project["scripts"] == {"hello": "hello_tool.cli:main"}
    assert project["requires-python"] == ">=3.13"


def test_build_pyproject_no_scripts_table():
    assert (
        "scripts" not in tomllib.loads(ex.build_pyproject("demo", "1.0.0"))["project"]
    )


def test_build_pyproject_invalid_name():
    with pytest.raises(ValueError):
        ex.build_pyproject("bad name", "1.0.0")


# ---------- read_project_metadata ----------


def test_read_project_metadata(tmp_path):
    path = tmp_path / "pyproject.toml"
    path.write_text(
        ex.build_pyproject("demo", "1.2.3", ["rich"], {"demo": "demo.cli:main"}),
        encoding="utf-8",
    )
    assert ex.read_project_metadata(path) == {
        "name": "demo",
        "version": "1.2.3",
        "requires_python": ">=3.12",
        "dependencies": ["rich"],
        "scripts": {"demo": "demo.cli:main"},
    }


def test_read_project_metadata_defaults(tmp_path):
    path = tmp_path / "pyproject.toml"
    path.write_text('[project]\nname = "x"\nversion = "0.1.0"\n', encoding="utf-8")
    assert ex.read_project_metadata(path) == {
        "name": "x",
        "version": "0.1.0",
        "requires_python": None,
        "dependencies": [],
        "scripts": {},
    }


@pytest.mark.parametrize(
    "text",
    [
        "",
        "[tool.ruff]\nline-length = 88\n",
        '[project]\nname = "x"\n',
        '[project]\nversion = "1"\n',
    ],
)
def test_read_project_metadata_invalid(tmp_path, text):
    path = tmp_path / "pyproject.toml"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError):
        ex.read_project_metadata(path)


# ---------- sort_versions ----------


def test_sort_versions_semver_example():
    expected = [
        "1.0.0-alpha",
        "1.0.0-alpha.1",
        "1.0.0-alpha.beta",
        "1.0.0-beta",
        "1.0.0-beta.2",
        "1.0.0-beta.11",
        "1.0.0-rc.1",
        "1.0.0",
    ]
    shuffled = [expected[i] for i in [7, 3, 0, 6, 5, 1, 4, 2]]
    assert ex.sort_versions(shuffled) == expected


def test_sort_versions_numbers_not_text():
    assert ex.sort_versions(["1.10.0", "1.9.0", "1.2.10", "1.2.9", "0.9.9"]) == [
        "0.9.9",
        "1.2.9",
        "1.2.10",
        "1.9.0",
        "1.10.0",
    ]


def test_sort_versions_build_metadata_ignored_and_stable():
    assert ex.sort_versions(["1.0.0+b2", "1.0.0-rc.1", "1.0.0+b1"]) == [
        "1.0.0-rc.1",
        "1.0.0+b2",
        "1.0.0+b1",
    ]


def test_sort_versions_empty():
    assert ex.sort_versions([]) == []


@pytest.mark.parametrize("bad", ["1.0", "1.0.0-", "1.0.0-alpha..1", "01.0.0", "1.0.0+"])
def test_sort_versions_invalid(bad):
    with pytest.raises(ValueError):
        ex.sort_versions(["1.0.0", bad])


# ---------- make_ci_workflow ----------

EXPECTED_WORKFLOW = """\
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
      - run: ruff check .
      - run: pytest
"""


def test_make_ci_workflow():
    result = ex.make_ci_workflow(["3.12", "3.13"], ["ruff check .", "pytest"])
    assert result == EXPECTED_WORKFLOW


def test_make_ci_workflow_name_and_single_version():
    result = ex.make_ci_workflow(["3.14"], ["pytest -q"], name="Tests")
    lines = result.splitlines()
    assert lines[0] == "name: Tests"
    assert '        python-version: ["3.14"]' in lines
    assert lines[-1] == "      - run: pytest -q"
    assert result.endswith("\n") and not result.endswith("\n\n")


@pytest.mark.parametrize(("versions", "commands"), [([], ["pytest"]), (["3.12"], [])])
def test_make_ci_workflow_invalid(versions, commands):
    with pytest.raises(ValueError):
        ex.make_ci_workflow(versions, commands)
