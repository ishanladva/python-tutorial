# Contributing

Thank you for helping other people learn Python. Please read these rules
before you open a pull request.

## Writing

- Use simple English and short sentences.
- Explain one idea at a time, then show an example.
- Define a new term the first time you use it.

## Code

- Follow [PEP 8](https://peps.python.org/pep-0008/) and use clear names.
- Use only concepts that earlier topics have taught.
- Add docstrings after topic 08 (Functions) and type hints after topic 18
  (Type hints). Exercise stubs always have a docstring, because the
  docstring is the question.
- Code from topic 18 onwards must pass mypy (`python tools/typecheck.py`).
- Every example must run without errors, without input and without the
  internet.
- Tests must not call real web services. Use `tools.http_server.serve()` to
  start a local fake server.
- Never commit passwords, API keys or personal data.

## Topic layout

Each topic folder contains:

| File | Purpose |
|---|---|
| `README.md` | What it is, why it matters, explanation, common mistakes, best practices, interview questions, summary |
| `examples.py` | Runnable examples with helpful comments |
| `exercises.py` | Function stubs for the learner to complete |
| `test_<topic>.py` | `pytest` tests, including edge cases |
| `solutions/solutions.py` | Clear solutions with short explanations |

Test files must have unique names (for example `test_loops.py`) so that one
`pytest` command can run every topic. Tests load the code with
`tools.loader.load(__file__)`. That loads `exercises.py` by default, or
`solutions/solutions.py` when `USE_SOLUTIONS=1` is set.

## Exercises

- Give at least 3 easy, 3 medium and 2 hard questions per topic.
- State the input, expected output and one sample for each.
- Keep solutions in the `solutions/` folder.
- Provide `pytest` tests, including edge cases.

## How to send a change

New to pull requests? Read GitHub's guide
[Contributing to a project](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project).

1. For a new topic or a big change, open an issue first so we can agree on it.
2. Fork this repository and clone your fork.
3. Set up the project:

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements-dev.txt
   ```

4. Create a branch, for example `git switch -c fix-loops-typo`.
5. Make your change and run the checks below.
6. Push the branch to your fork and open a pull request against `main`.
   CI runs the same checks on Windows and Linux.

## Pull requests

- One topic or fix per pull request.
- Tests and lint checks must pass:

  ```bash
  ruff check .
  ruff format --check .
  python tools/typecheck.py
  USE_SOLUTIONS=1 pytest
  ```

- Do not copy content from books, courses or other repositories without
  permission.

## AI prompt for new topics

You may use this prompt to draft a topic. Replace the values in square
brackets. Always review, run and test the result before you submit it.

```text
You are an experienced Python teacher and code reviewer.

Create learning material for this topic:
- Topic: [TOPIC NAME]
- Level: [Beginner / Intermediate / Advanced]
- Topics already taught: [LIST]
- Python version: 3.12 or newer

Create these files:
1. README.md: what it is, why it matters, explanation with small
   examples, common mistakes, best practices and a short summary.
2. examples.py: runnable examples with helpful comments.
3. exercises.py: 3 easy, 3 medium and 2 hard questions, written as
   function stubs with a docstring and a sample input and output.
4. test_[topic].py: pytest tests, including edge cases. Use a file name
   that no other topic uses, for example test_loops.py.
5. solutions/solutions.py: clear solutions with short explanations.
6. Five interview questions with answers, added to README.md.

Rules:
- Use simple English.
- Follow PEP 8.
- Use only concepts from this topic and the topics already taught.
- Do not use third-party libraries unless the topic needs them
  (pytest is allowed for tests).

Before finishing, check that the examples run, the solutions pass
the tests and the questions match the level. If you cannot run the
code, say so.
```
