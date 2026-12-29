"""Solutions for topic 20: APIs.

Try the exercises yourself before you read these.
"""

import json
import time
from collections.abc import Callable
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin
from urllib.request import Request, urlopen


class ApiError(Exception):
    """Raised when the server answers with an error status (4xx or 5xx)."""

    def __init__(self, status: int, message: str) -> None:
        super().__init__(f"HTTP {status}: {message}")
        self.status = status
        self.message = message


# ---------- Easy ----------


def build_url(base: str, path: str, params: dict[str, Any] | None = None) -> str:
    """Join a base URL, a path and optional query parameters."""
    url = base.rstrip("/") + "/" + path.lstrip("/")
    if params:
        url += "?" + urlencode(params)
    return url


def status_category(code: int) -> str:
    """Name the category of an HTTP status code."""
    match code // 100:
        case 1:
            return "informational"
        case 2:
            return "success"
        case 3:
            return "redirect"
        case 4:
            return "client error"
        case 5:
            return "server error"
    raise ValueError(f"Not an HTTP status code: {code}")


def auth_headers(token: str) -> dict[str, str]:
    """Build the headers for an authenticated JSON request."""
    if not token.strip():
        raise ValueError("token must not be empty")
    return {"Authorization": f"Bearer {token}", "Accept": "application/json"}


# ---------- Medium ----------


def send(request: Request, timeout: float) -> Any:
    """Send a request and decode the JSON reply, turning HTTP errors into ApiError."""
    try:
        with urlopen(request, timeout=timeout) as response:
            return json.load(response)
    except HTTPError as error:
        # "from error" keeps the original exception attached for debugging.
        raise ApiError(error.code, str(error.reason)) from error


def get_json(url: str, timeout: float = 5.0) -> Any:
    """Send a GET request and return the decoded JSON body."""
    request = Request(url, headers={"Accept": "application/json"})
    return send(request, timeout)


def post_json(url: str, data: Any, timeout: float = 5.0) -> Any:
    """Send data as JSON with a POST request and return the decoded reply."""
    request = Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json", "Accept": "application/json"},
    )
    return send(request, timeout)


def extract_users(payload: dict[str, Any]) -> list[tuple[str, str]]:
    """Pull names and emails out of a nested API response."""
    users = payload.get("data", {}).get("users", [])
    result = []
    for user in users:
        # .get() with a default handles missing keys at every level.
        email = (user.get("contact") or {}).get("email")
        if email:
            result.append((user["name"], email))
    return result


# ---------- Hard ----------


def fetch_all_pages(url: str, max_pages: int = 100) -> list[Any]:
    """Collect the items from every page of a paginated API."""
    items: list[Any] = []
    next_url: str | None = url
    pages = 0
    while next_url is not None:
        pages += 1
        if pages > max_pages:
            raise RuntimeError(f"More than {max_pages} pages")
        page = get_json(next_url)
        items.extend(page["items"])
        link = page.get("next")
        # urljoin handles both "/users?page=2" and full URLs.
        next_url = urljoin(next_url, link) if link else None
    return items


def is_temporary(error: Exception) -> bool:
    """Return True for errors that are worth retrying."""
    if isinstance(error, ApiError):
        return error.status >= 500
    return isinstance(error, URLError)


def get_with_retry(
    url: str,
    retries: int = 3,
    backoff: float = 0.1,
    sleep: Callable[[float], None] = time.sleep,
) -> Any:
    """Call get_json(url), retrying temporary failures."""
    for attempt in range(retries + 1):
        try:
            return get_json(url)
        except (ApiError, URLError) as error:
            if not is_temporary(error) or attempt == retries:
                raise
            sleep(backoff * 2**attempt)  # 0.1, 0.2, 0.4, ...
    raise AssertionError("unreachable")
