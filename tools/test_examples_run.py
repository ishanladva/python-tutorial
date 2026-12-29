"""Check that every examples.py file runs without errors."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = sorted(
    path for path in ROOT.glob("*/*/examples.py") if ".venv" not in path.parts
)


def test_examples_found():
    assert EXAMPLES, "No examples.py files were found."


@pytest.mark.parametrize("path", EXAMPLES, ids=lambda p: p.parent.name)
def test_example_runs(path):
    result = subprocess.run(
        [sys.executable, str(path)],
        cwd=path.parent,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONUTF8": "1"},
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr
