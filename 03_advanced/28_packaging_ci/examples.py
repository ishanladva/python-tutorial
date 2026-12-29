"""Examples for topic 28: Packaging and CI.

Run this file with: python examples.py

It creates a tiny package in a temporary folder, reads its metadata and
shows what building and CI would do. Building for real needs the internet
(pip downloads the build backend), so this file only prints the commands.
"""

import re
import subprocess
import sys
import tempfile
import tomllib
from importlib import metadata
from pathlib import Path

PYPROJECT = """\
[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "hello-tool"
version = "0.1.0"
description = "Say hello from the terminal."
requires-python = ">=3.12"
dependencies = []

[project.scripts]
hello = "hello_tool.cli:main"
"""

CLI = '''\
"""Command-line interface for hello-tool."""

import argparse
import sys


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="hello")
    parser.add_argument("name", nargs="?", default="world")
    args = parser.parse_args(argv)
    print(f"Hello, {args.name}!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder) / "hello-tool"
    package = root / "src" / "hello_tool"
    package.mkdir(parents=True)
    (root / "pyproject.toml").write_text(PYPROJECT, encoding="utf-8")
    (package / "__init__.py").write_text('__version__ = "0.1.0"\n', encoding="utf-8")
    (package / "cli.py").write_text(CLI, encoding="utf-8")

    print("Created this project:")
    for path in sorted(root.rglob("*")):
        print("  ", path.relative_to(root).as_posix())

    # ---------- Reading the metadata ----------

    with open(root / "pyproject.toml", "rb") as file:
        project = tomllib.load(file)["project"]
    print("Name:", project["name"], "| version:", project["version"])
    print("Entry points:", project["scripts"])

    # ---------- What the wheel will be called ----------

    distribution = re.sub(r"[-_.]+", "_", project["name"]).lower()
    print("Wheel name:", f"{distribution}-{project['version']}-py3-none-any.whl")

    # ---------- Running the entry point without installing ----------

    result = subprocess.run(
        [sys.executable, "-m", "hello_tool.cli", "Ana"],
        cwd=root / "src",
        capture_output=True,
        text=True,
        check=True,
    )
    print("Running the CLI:", result.stdout.strip())

    print("To build and install it for real:")
    print("   cd", root)
    print("   python -m pip install build")
    print("   python -m build             # creates dist/*.tar.gz and dist/*.whl")
    print("   pip install -e .            # editable install, adds the 'hello' command")

# ---------- Entry points of installed packages ----------

console_scripts = metadata.entry_points(group="console_scripts")
names = sorted(entry.name for entry in console_scripts)[:5]
print("Some installed commands:", names)

# ---------- Semantic versioning ----------


def bump(version: str, part: str) -> str:
    major, minor, patch = (int(x) for x in version.split("."))
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


for part in ["patch", "minor", "major"]:
    print(f"1.4.2 + {part} -> {bump('1.4.2', part)}")

# ---------- This repository's own CI workflow ----------

workflow = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "ci.yml"
if workflow.exists():
    lines = workflow.read_text(encoding="utf-8").splitlines()
    run_steps = [line.strip() for line in lines if line.strip().startswith("- run:")]
    print("This repository's CI runs:")
    for step in run_steps:
        print("  ", step)
