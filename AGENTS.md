# Notes for AI agents and contributors

See CONTRIBUTING.md for the writing, code and exercise rules.

## Commands

```bash
python -m venv .venv
.venv/Scripts/activate              # macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check .
ruff format --check .
USE_SOLUTIONS=1 pytest              # what CI runs: tests the official solutions
pytest 01_beginner/05_loops         # tests a learner's exercises.py (fails on stubs)
```

## Conventions

- Tests load code with `tools.loader.load(__file__)`, which picks
  `exercises.py` or `solutions/solutions.py` (when `USE_SOLUTIONS=1`).
  Projects pass `learner=` and `solution=` file names.
- Test file names must be unique across the repo (`test_<topic>.py`).
- `tools/test_examples_run.py` runs every `*/*/examples.py`, with no stdin,
  so examples must not call `input()` and must not fail.
- Examples that write files use an `output/` folder next to the script
  (git-ignored).
- Ruff does not format Markdown (`*.md` excluded) because lessons show some
  styles on purpose.
- Dev tool versions are pinned in `requirements-dev.txt` and `pyproject.toml`.
