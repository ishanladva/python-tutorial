"""Exercises for topic 20: APIs.

Replace each "pass" with your answer, then run:
    pytest 02_intermediate/20_apis

Use only the standard library (urllib, json). Always pass a timeout to
urlopen().
"""

import json  # noqa: F401 (you will need it below)
import time
from collections.abc import Callable
from typing import Any
from urllib.error import HTTPError, URLError  # noqa: F401
from urllib.parse import urlencode, urljoin  # noqa: F401
from urllib.request import Request, urlopen  # noqa: F401


class ApiError(Exception):
    """Raised when the server answers with an error status (4xx or 5xx).

    This class is complete. Use it in get_json() and post_json().
    """

    def __init__(self, status: int, message: str) -> None:
        super().__init__(f"HTTP {status}: {message}")
        self.status = status
        self.message = message


# ---------- Easy ----------


def build_url(base: str, path: str, params: dict[str, Any] | None = None) -> str:
    """Join a base URL, a path and optional query parameters.

    Use exactly one "/" between base and path. Encode params with
    urlencode(), in the order given. Add no "?" if params is empty or None.

    Sample: build_url("https://api.example.com/", "/users", {"page": 2, "q": "a b"})
        -> "https://api.example.com/users?page=2&q=a+b"
    """
    # Write your code here.
    pass


def status_category(code: int) -> str:
    """Name the category of an HTTP status code.

    100-199: "informational", 200-299: "success", 300-399: "redirect",
    400-499: "client error", 500-599: "server error".
    Raise ValueError for any other number.

    Sample: status_category(404) -> "client error"
    """
    # Write your code here.
    pass


def auth_headers(token: str) -> dict[str, str]:
    """Build the headers for an authenticated JSON request.

    Raise ValueError if the token is empty or only spaces.

    Sample: auth_headers("abc")
        -> {"Authorization": "Bearer abc", "Accept": "application/json"}
    """
    # Write your code here.
    pass


# ---------- Medium ----------


def get_json(url: str, timeout: float = 5.0) -> Any:
    """Send a GET request and return the decoded JSON body.

    Send the header "Accept: application/json". If the server answers with
    an error status, raise ApiError(status, reason). Let URLError (no
    answer at all) happen normally.

    Sample: get_json(server + "/users/1") -> {"id": 1, "name": "Ana"}
    """
    # Write your code here.
    pass


def post_json(url: str, data: Any, timeout: float = 5.0) -> Any:
    """Send data as JSON with a POST request and return the decoded reply.

    Send the headers "Content-Type: application/json" and
    "Accept: application/json". Raise ApiError for error statuses.

    Sample: post_json(server + "/users", {"name": "Ana"}) -> {"id": 7, ...}
    """
    # Write your code here.
    pass


def extract_users(payload: dict[str, Any]) -> list[tuple[str, str]]:
    """Pull names and emails out of a nested API response.

    The payload looks like:
        {"data": {"users": [{"name": "Ana", "contact": {"email": "a@x.io"}}]}}
    Skip users that have no contact or no email. A payload without "data"
    or "users" gives [].

    Sample: extract_users(payload_above) -> [("Ana", "a@x.io")]
    """
    # Write your code here.
    pass


# ---------- Hard ----------


def fetch_all_pages(url: str, max_pages: int = 100) -> list[Any]:
    """Collect the items from every page of a paginated API.

    Each page is JSON like {"items": [...], "next": "/users?page=2"}.
    "next" may be a relative or absolute URL, or null on the last page.
    Resolve it against the current page's URL with urljoin(). Use
    get_json() to fetch each page. Raise RuntimeError if there are more
    than max_pages pages.

    Sample: fetch_all_pages(server + "/users") -> [user1, user2, user3]
    """
    # Write your code here.
    pass


def get_with_retry(
    url: str,
    retries: int = 3,
    backoff: float = 0.1,
    sleep: Callable[[float], None] = time.sleep,
) -> Any:
    """Call get_json(url), retrying temporary failures.

    Temporary failures are ApiError with status 500 or more, and URLError.
    Do not retry other errors (such as 404): raise them at once.
    Try at most retries + 1 times. Before retry number n (starting at 0),
    call sleep(backoff * 2 ** n). If every attempt fails, raise the last
    error.

    Sample: with retries=3 and backoff=0.1, the waits are 0.1, 0.2, 0.4.
    """
    # Write your code here.
    pass
