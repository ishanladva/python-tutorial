# Notes for AI agents and contributors

See CONTRIBUTING.md for the writing, code and exercise rules.

## Commands

```bash
python -m venv .venv
.venv/Scripts/activate              # macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check .
ruff format --check .
python tools/typecheck.py           # mypy on tools/ and every typed solution (topic 18+)
USE_SOLUTIONS=1 pytest              # what CI runs: tests the official solutions
pytest 02_intermediate/19_testing_logging/example_tests.py   # not collected by default
pytest 01_beginner/05_loops         # tests a learner's exercises.py (fails on stubs)
```

## Conventions

- Tests load code with `tools.loader.load(__file__)`, which picks
  `exercises.py` or `solutions/solutions.py` (when `USE_SOLUTIONS=1`).
  Projects pass `learner=` and `solution=` file names.
- Test file names must be unique across the repo (`test_<topic>.py`).
- `tools/test_examples_run.py` runs every `*/*/examples.py`, with no stdin,
  so examples must not call `input()`, must not need the internet and must
  not fail. Examples that start processes keep all code under
  `if __name__ == "__main__":`.
- Network tests use `tools.http_server.serve(routes)` (a local server in a
  thread). Never call real APIs in tests.
- Examples that write files use an `output/` folder next to the script
  (git-ignored) or a temporary folder.
- Only use concepts taught in earlier topics. Docstrings from topic 08, type
  hints from topic 18 (code from topic 18 on must pass mypy).
- Ruff does not format Markdown (`*.md` excluded) because lessons show some
  styles on purpose.
- Dev tool versions are pinned in `requirements-dev.txt` and `pyproject.toml`.
- `projects/03_async_api_client` is a real package with its own
  `pyproject.toml` (src layout); CI builds and installs it.
