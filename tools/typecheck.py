"""Run mypy on every typed part of the repository.

Type hints are taught in topic 18, so this checks:
    - tools/
    - the solutions and examples of topics 18 onwards
    - the solutions of projects 2 and 3

Every topic has a module called "solutions", so each folder is checked in a
separate mypy run.

Usage: python tools/typecheck.py
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIRST_TYPED_TOPIC = "18"


def targets() -> list[list[Path]]:
    """Return groups of paths; each group is checked in one mypy run."""
    groups = [[ROOT / "tools"]]
    folders = [
        *sorted((ROOT / "02_intermediate").glob("*")),
        *sorted((ROOT / "03_advanced").glob("*")),
        *sorted((ROOT / "projects").glob("*")),
    ]
    for folder in folders:
        if not (folder / "solutions").is_dir():
            continue
        if folder.parent.name == "02_intermediate" and folder.name < FIRST_TYPED_TOPIC:
            continue
        if folder.parent.name == "projects" and folder.name.startswith("01"):
            continue
        group = [folder / "solutions"]
        if (folder / "examples.py").exists():
            group.append(folder / "examples.py")
        groups.append(group)
    return groups


def main() -> int:
    failed = 0
    for group in targets():
        names = " ".join(path.relative_to(ROOT).as_posix() for path in group)
        print(f"mypy {names}", flush=True)
        result = subprocess.run([sys.executable, "-m", "mypy", *map(str, group)])
        failed = failed or result.returncode
    return failed


if __name__ == "__main__":
    sys.exit(main())
