# Project 3: Async API Client, Packaged as a Tool

Build `asyncfetch`, a command-line tool that downloads many JSON URLs at the
same time, retries temporary failures, prints a report and saves the
results. Then package it, so `pip install` gives you an `asyncfetch`
command.

This project uses the Advanced level: async (topic 22), concurrency
(topic 21), performance (topic 24) and packaging (topic 28), plus HTTP
(topic 20), dataclasses and type hints.

## What you will build

```text
$ asyncfetch https://api.github.com https://httpbin.org/json https://httpbin.org/status/503 --retries 1
OK 200 https://api.github.com
OK 200 https://httpbin.org/json
FAIL 503 https://httpbin.org/status/503 (HTTP 503)
2/3 succeeded

$ asyncfetch --file urls.txt --concurrency 10 --output results.json
...
$ echo $?
0
```

The exit code is `0` when every URL worked and `1` otherwise, so the tool
works well in scripts and CI.

## Design

```text
main()                      parse arguments, print the report, save JSON
 └─ fetch_many()            run many fetches, at most N at a time (Semaphore)
     └─ fetch_with_retry()  retry 429/5xx/connection errors with backoff
         └─ fetch_json()    async wrapper: asyncio.to_thread(...)
             └─ get_json_blocking()   one urllib request, JSON decoding, errors
```

### Why `asyncio.to_thread`?

The standard library has no async HTTP client. `urllib` is blocking, so each
request runs in a worker thread, while `asyncio` coordinates them: limits,
retries, timeouts and ordering. This keeps the project free of third-party
dependencies.

In production you would usually use an async HTTP library such as
**httpx** (`httpx.AsyncClient`) or **aiohttp**, which do not need threads.
Because the network code is isolated in `get_json_blocking` and
`fetch_json`, swapping it later is a small change. That is a good design
lesson in itself.

## Project layout

```text
03_async_api_client/
├── pyproject.toml          # package metadata and the asyncfetch command
├── README.md
├── src/
│   └── asyncfetch.py       # your code (a single-module package)
├── solutions/
│   └── asyncfetch.py       # the official solution
└── test_asyncfetch.py
```

`pyproject.toml` uses the src layout (topic 28) and declares the command:

```toml
[project.scripts]
asyncfetch = "asyncfetch:main"
```

## Steps

Open [src/asyncfetch.py](src/asyncfetch.py). `FetchError`, `FetchResult` and
`build_parser()` are complete. Implement the rest in order and run the tests
after each step:

```bash
pytest projects/03_async_api_client
```

The tests start a local HTTP server (with slow, failing and flaky
endpoints), so they never touch the internet.

1. **`get_json_blocking`**: one request with `urllib`, with headers, a
   timeout and clear `FetchError`s.
2. **`fetch_json`** and **`fetch_with_retry`**: make it async and add
   retries with exponential backoff. The `sleep` parameter lets the tests
   replace `asyncio.sleep` with a fake, so they run instantly (dependency
   injection, topic 26).
3. **`fetch_many`**: limit concurrency with an `asyncio.Semaphore` and keep
   the results in URL order with `asyncio.gather`.
4. **`summarize`**, **`format_report`**, **`read_urls`**: reporting helpers.
5. **`main`**: connect everything to the command line.

## Package and install it

When the tests pass:

```bash
pip install -e projects/03_async_api_client    # editable install
asyncfetch --help
asyncfetch https://httpbin.org/json
```

Build the distribution files:

```bash
python -m pip install build
python -m build projects/03_async_api_client
ls projects/03_async_api_client/dist
# asyncfetch-0.1.0-py3-none-any.whl  asyncfetch-0.1.0.tar.gz
```

Install the wheel into a fresh virtual environment to check that the package
really works on its own:

```bash
python -m venv /tmp/try-asyncfetch
/tmp/try-asyncfetch/bin/pip install projects/03_async_api_client/dist/*.whl
/tmp/try-asyncfetch/bin/asyncfetch --version
```

(On Windows, use `\try-asyncfetch\Scripts\pip` and `...\Scripts\asyncfetch`.)

To try the official solution without installing, run
`python projects/03_async_api_client/solutions/asyncfetch.py --help`.

## Be a good API citizen

- Keep `--concurrency` modest (5-10) for servers you do not own.
- Respect `429 Too Many Requests`; the retry with backoff helps.
- Set a clear `User-Agent` (the tool sends `asyncfetch/<version>`).
- Never put API tokens on the command line or in `urls.txt` files you
  commit.

## Stretch goals

- Add `--header "Authorization: Bearer $TOKEN"` support, reading secrets
  from environment variables.
- Honour the `Retry-After` header on 429 and 503 responses.
- Add a global `--deadline` with `asyncio.timeout`.
- Show a live progress line with `asyncio.as_completed`.
- Replace the thread-based transport with `httpx.AsyncClient` (add it as a
  dependency in `pyproject.toml`) and compare the speed for 200 URLs.
- Add a GitHub Actions workflow that builds the wheel and runs the tests on
  three Python versions.

## What you practised

- `asyncio`: `to_thread`, `gather`, `Semaphore`, retries with backoff
- Error handling and clean domain exceptions
- Dependency injection for fast, reliable tests
- A testable command-line interface with `argparse` and exit codes
- Packaging with `pyproject.toml`, entry points, wheels and editable installs
