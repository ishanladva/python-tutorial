"""asyncfetch: fetch many JSON URLs concurrently from the command line.

Usage examples (after "pip install -e projects/03_async_api_client"):
    asyncfetch https://api.example.com/a https://api.example.com/b
    asyncfetch --file urls.txt --concurrency 10 --retries 3 --output results.json

Complete every part marked "Write your code here", then run:
    pytest projects/03_async_api_client
The README explains each step.
"""

import argparse
import asyncio
import json  # noqa: F401 (you will need it below)
import sys
import time  # noqa: F401 (you will need it below)
from collections.abc import Awaitable, Callable, Sequence
from dataclasses import asdict, dataclass  # noqa: F401 (asdict is useful in main)
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError  # noqa: F401
from urllib.request import Request, urlopen  # noqa: F401

__version__ = "0.1.0"

type Sleep = Callable[[float], Awaitable[None]]


# ---------- Given: errors and results (complete) ----------


class FetchError(Exception):
    """A request failed. status is the HTTP status, or None if there was no answer."""

    def __init__(self, message: str, status: int | None = None) -> None:
        super().__init__(message)
        self.status = status

    @property
    def retryable(self) -> bool:
        """True for errors that may go away: no answer, 429 and 5xx."""
        return self.status is None or self.status == 429 or self.status >= 500


@dataclass
class FetchResult:
    """The outcome of fetching one URL."""

    url: str
    status: int | None = None
    data: Any = None
    error: str | None = None
    attempts: int = 0
    elapsed: float = 0.0

    @property
    def ok(self) -> bool:
        return self.error is None


# ---------- Step 1: one blocking request ----------


def get_json_blocking(url: str, timeout: float) -> tuple[int, Any]:
    """Send one GET request and return (status, decoded JSON).

    Send the headers "Accept: application/json" and
    "User-Agent: asyncfetch/<__version__>". Raise FetchError:
        - FetchError(f"HTTP {code}", status=code) for an HTTPError
        - FetchError(f"connection failed: {reason}") (status None) for a
          URLError or another OSError, such as a timeout
        - FetchError("response is not valid JSON", status=status) when the
          body cannot be decoded
    """
    # Write your code here.
    raise NotImplementedError


# ---------- Step 2: make it async ----------


async def fetch_json(url: str, *, timeout: float = 10.0) -> tuple[int, Any]:
    """Run get_json_blocking in a worker thread with asyncio.to_thread."""
    # Write your code here.
    raise NotImplementedError


async def fetch_with_retry(
    url: str,
    *,
    retries: int = 2,
    timeout: float = 10.0,
    backoff: float = 0.5,
    sleep: Sleep = asyncio.sleep,
) -> FetchResult:
    """Fetch one URL, retrying temporary failures. Never raise FetchError.

    Try at most retries + 1 times. After a failed attempt number n
    (starting at 0), if the error is retryable and attempts are left, await
    sleep(backoff * 2 ** n) and try again. Return a FetchResult with:
        status, data      from the successful attempt
        status, error     str(error) from the last failed attempt
        attempts          how many attempts were made
        elapsed           total seconds, measured with time.perf_counter()
    """
    # Write your code here.
    raise NotImplementedError


# ---------- Step 3: many requests ----------


async def fetch_many(
    urls: Sequence[str],
    *,
    concurrency: int = 5,
    retries: int = 2,
    timeout: float = 10.0,
    backoff: float = 0.5,
) -> list[FetchResult]:
    """Fetch all URLs with fetch_with_retry, at most `concurrency` at a time.

    Use an asyncio.Semaphore and asyncio.gather. The results keep the order
    of urls. Raise ValueError if concurrency is less than 1.
    """
    # Write your code here.
    raise NotImplementedError


# ---------- Step 4: reporting ----------


def summarize(results: Sequence[FetchResult]) -> dict[str, Any]:
    """Return {"total", "ok", "failed", "average_seconds"}.

    average_seconds is the mean of elapsed, rounded to 3 decimals (0.0 for
    no results).
    """
    # Write your code here.
    raise NotImplementedError


def format_report(results: Sequence[FetchResult]) -> str:
    """One line per result, then "<ok>/<total> succeeded".

    Lines look like:
        OK 200 http://a
        FAIL - http://b (connection failed: refused)
    Use "-" when there is no status. Add " (<error>)" only for failures.
    """
    # Write your code here.
    raise NotImplementedError


def read_urls(path: Path) -> list[str]:
    """Read URLs from a text file: one per line.

    Strip spaces; skip blank lines and lines that start with "#".
    """
    # Write your code here.
    raise NotImplementedError


# ---------- Step 5: the command line ----------


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line parser. This function is complete."""
    parser = argparse.ArgumentParser(
        prog="asyncfetch", description="Fetch many JSON URLs concurrently."
    )
    parser.add_argument("urls", nargs="*", help="URLs to fetch")
    parser.add_argument("-f", "--file", type=Path, help="a file with one URL per line")
    parser.add_argument("-c", "--concurrency", type=int, default=5, help="default: 5")
    parser.add_argument("-r", "--retries", type=int, default=2, help="default: 2")
    parser.add_argument("-t", "--timeout", type=float, default=10.0, help="seconds")
    parser.add_argument(
        "--backoff", type=float, default=0.5, help="first wait, seconds"
    )
    parser.add_argument("-o", "--output", type=Path, help="write results as JSON")
    parser.add_argument(
        "--version", action="version", version=f"asyncfetch {__version__}"
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command line. Return 0 if every URL worked, otherwise 1.

    - Parse argv. Collect URLs from the arguments and from --file.
    - If there are no URLs, or concurrency < 1, or retries < 0, call
      parser.error(...) (it exits with code 2).
    - Run fetch_many with asyncio.run(), print format_report().
    - With --output, write a JSON list of asdict(result) for every result.
    """
    # Write your code here.
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
