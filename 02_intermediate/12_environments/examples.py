"""Examples for topic 12: Environments.

Run this file with: python examples.py
"""

import sys
import sysconfig
import tomllib
from importlib import metadata
from pathlib import Path

# ---------- Which Python is running? ----------

print("Python executable:", sys.executable)
version = sys.version_info
print(f"Python version: {version.major}.{version.minor}.{version.micro}")

# ---------- Are we in a virtual environment? ----------

print("sys.prefix:     ", sys.prefix)
print("sys.base_prefix:", sys.base_prefix)
if sys.prefix != sys.base_prefix:
    print("A virtual environment is active.")
else:
    print("No virtual environment is active.")

# Packages are installed into this folder.
print("site-packages:", sysconfig.get_paths()["purelib"])

# ---------- Installed packages ----------

for name in ["pytest", "ruff", "surely-not-installed"]:
    try:
        print(f"{name} {metadata.version(name)} is installed")
    except metadata.PackageNotFoundError:
        print(f"{name} is not installed")

# ---------- Reading TOML ----------

sample = """
[project]
name = "weather-app"
version = "0.1.0"
dependencies = ["requests>=2.31,<3", "rich"]

[project.optional-dependencies]
dev = ["pytest", "ruff"]
"""

config = tomllib.loads(sample)
project = config["project"]
print("Project:", project["name"], project["version"])
for dependency in project["dependencies"]:
    print("  needs", dependency)
print("Dev tools:", project["optional-dependencies"]["dev"])

# This repository's own pyproject.toml is two folders up.
repo_pyproject = Path(__file__).resolve().parents[2] / "pyproject.toml"
if repo_pyproject.exists():
    with open(repo_pyproject, "rb") as file:  # tomllib needs binary mode
        repo_config = tomllib.load(file)
    print("This repository is called:", repo_config["project"]["name"])

# ---------- Comparing versions ----------

print('"1.10" < "1.9" as strings:', "1.10" < "1.9")  # True, but wrong!
print("(1, 10) < (1, 9) as numbers:", (1, 10) < (1, 9))  # False, correct
