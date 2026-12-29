"""asyncfetch: fetch many JSON URLs concurrently from the command line.

Official solution. Usage examples:
    asyncfetch https://api.example.com/a https://api.example.com/b
    asyncfetch --file urls.txt --concurrency 10 --retries 3 --output results.json
"""

import argparse
import asyncio
import json
import sys
import time
from collections.abc import Awaitable, Callable, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

__version__ = "0.1.0"

type Sleep = Callable[[float], Awaitable[None]]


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


# ---------- One request ----------


def get_json_blocking(url: str, timeout: float) -> tuple[int, Any]:
    """Send one GET request and return (status, decoded JSON). Blocking."""
    request = Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": f"asyncfetch/{__version__}",
        },
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            status = response.status
            body = response.read()
    except HTTPError as error:
        raise FetchError(f"HTTP {error.code}", status=error.code) from None
    except (URLError, OSError) as error:
        # URLError wraps connection problems; timeouts are OSErrors too.
        reason = getattr(error, "reason", error)
        raise FetchError(f"connection failed: {reason}") from None
    try:
        return status, json.loads(body)
    except json.JSONDecodeError:
        raise FetchError("response is not valid JSON", status=status) from None


async def fetch_json(url: str, *, timeout: float = 10.0) -> tuple[int, Any]:
    """Async version of get_json_blocking: run it in a worker thread."""
    return await asyncio.to_thread(get_json_blocking, url, timeout)


async def fetch_with_retry(
    url: str,
    *,
    retries: int = 2,
    timeout: float = 10.0,
    backoff: float = 0.5,
    sleep: Sleep = asyncio.sleep,
) -> FetchResult:
    """Fetch one URL, retrying temporary failures. Never raises FetchError."""
    result = FetchResult(url)
    start = time.perf_counter()
    for attempt in range(retries + 1):
        result.attempts = attempt + 1
        try:
            result.status, result.data = await fetch_json(url, timeout=timeout)
            result.error = None
            break
        except FetchError as error:
            result.status, result.error = error.status, str(error)
            if not error.retryable or attempt == retries:
                break
            await sleep(backoff * 2**attempt)  # 0.5, 1, 2, ... seconds
    result.elapsed = time.perf_counter() - start
    return result


# ---------- Many requests ----------


async def fetch_many(
    urls: Sequence[str],
    *,
    concurrency: int = 5,
    retries: int = 2,
    timeout: float = 10.0,
    backoff: float = 0.5,
) -> list[FetchResult]:
    """Fetch all URLs, at most `concurrency` at a time. Results keep the URL order."""
    if concurrency < 1:
        raise ValueError("concurrency must be at least 1")
    semaphore = asyncio.Semaphore(concurrency)

    async def fetch_one(url: str) -> FetchResult:
        async with semaphore:
            return await fetch_with_retry(
                url, retries=retries, timeout=timeout, backoff=backoff
            )

    return list(await asyncio.gather(*(fetch_one(url) for url in urls)))


# ---------- Reporting ----------


def summarize(results: Sequence[FetchResult]) -> dict[str, Any]:
    """Count successes and failures and the average time per URL."""
    ok = sum(1 for result in results if result.ok)
    average = sum(r.elapsed for r in results) / len(results) if results else 0.0
    return {
        "total": len(results),
        "ok": ok,
        "failed": len(results) - ok,
        "average_seconds": round(average, 3),
    }


def format_report(results: Sequence[FetchResult]) -> str:
    """One line per URL, then a summary line."""
    lines = []
    for result in results:
        label = "OK" if result.ok else "FAIL"
        status = "-" if result.status is None else str(result.status)
        line = f"{label} {status} {result.url}"
        if not result.ok:
            line += f" ({result.error})"
        lines.append(line)
    summary = summarize(results)
    lines.append(f"{summary['ok']}/{summary['total']} succeeded")
    return "\n".join(lines)


def read_urls(path: Path) -> list[str]:
    """Read URLs from a text file: one per line; skip blank lines and # comments."""
    urls = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            urls.append(line)
    return urls


# ---------- Command line ----------


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line parser."""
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
    """Run the command line. Return 0 if every URL worked, otherwise 1."""
    parser = build_parser()
    args = parser.parse_args(argv)
    urls = list(args.urls)
    if args.file:
        urls += read_urls(args.file)
    if not urls:
        parser.error("give at least one URL or --file")
    if args.concurrency < 1 or args.retries < 0:
        parser.error("--concurrency must be at least 1 and --retries at least 0")

    results = asyncio.run(
        fetch_many(
            urls,
            concurrency=args.concurrency,
            retries=args.retries,
            timeout=args.timeout,
            backoff=args.backoff,
        )
    )
    print(format_report(results))
    if args.output:
        payload = [asdict(result) for result in results]
        args.output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return 0 if all(result.ok for result in results) else 1


if __name__ == "__main__":
    sys.exit(main())
