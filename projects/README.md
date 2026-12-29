# Projects

Each level ends with a project that combines its topics.

| Level | Project | You practise |
|---|---|---|
| Beginner | [Command-line to-do app](01_todo_app/README.md) | functions, errors, JSON files, `sys.argv` |
| Intermediate | [Expense tracker with tests](02_expense_tracker/README.md) | dataclasses, `Decimal`, CSV, logging, `argparse`, writing tests |
| Advanced | [Async API client packaged as a tool](03_async_api_client/README.md) | `asyncio`, retries, concurrency limits, packaging, entry points |

Run a project's tests against your code, or against the official solution:

```bash
pytest projects/02_expense_tracker
USE_SOLUTIONS=1 pytest projects/02_expense_tracker
```
