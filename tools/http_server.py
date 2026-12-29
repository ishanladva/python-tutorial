"""A tiny local HTTP server for tests, so no test needs the internet.

Usage:

    from tools.http_server import serve

    routes = {
        "/users": (200, [{"name": "Ana"}]),           # fixed response
        "/echo": lambda request: (200, request.json()),  # computed response
    }
    with serve(routes) as server:
        url = server.url + "/users"
        ...
        print(len(server.requests))

A response body that is a ``str`` or ``bytes`` is sent as plain text.
Anything else is sent as JSON. Unknown paths return 404.
"""

import json
import threading
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlsplit


@dataclass
class Request:
    """One request that the server received."""

    method: str
    path: str
    query: dict[str, str]
    headers: dict[str, str]
    body: bytes

    def json(self) -> Any:
        """Return the request body decoded as JSON."""
        return json.loads(self.body or b"null")


type Response = tuple[int, Any]
type Route = Response | Callable[[Request], Response]


@dataclass
class LocalServer:
    """Information about a running server."""

    url: str
    requests: list[Request] = field(default_factory=list)

    def count(self, path: str) -> int:
        """Return how many requests were made to path."""
        return sum(1 for request in self.requests if request.path == path)


def delayed(seconds: float, response: Response) -> Callable[[Request], Response]:
    """Return a route that waits before it answers."""

    def handler(request: Request) -> Response:
        time.sleep(seconds)
        return response

    return handler


def flaky(failures: int, response: Response, status: int = 503) -> Callable:
    """Return a route that fails ``failures`` times, then succeeds."""
    calls = {"count": 0}

    def handler(request: Request) -> Response:
        calls["count"] += 1
        if calls["count"] <= failures:
            return status, {"error": "try again"}
        return response

    return handler


@contextmanager
def serve(routes: dict[str, Route]) -> Iterator[LocalServer]:
    """Run a local HTTP server in a background thread."""
    info = LocalServer(url="")
    lock = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        def handle_any(self) -> None:
            parts = urlsplit(self.path)
            length = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(length) if length else b""
            query = {key: values[-1] for key, values in parse_qs(parts.query).items()}
            request = Request(self.command, parts.path, query, dict(self.headers), body)
            with lock:
                info.requests.append(request)

            route = routes.get(parts.path)
            if route is None:
                status, payload = 404, {"error": "not found"}
            elif callable(route):
                status, payload = route(request)
            else:
                status, payload = route

            if isinstance(payload, bytes):
                data, content_type = payload, "text/plain"
            elif isinstance(payload, str):
                data, content_type = payload.encode("utf-8"), "text/plain"
            else:
                data, content_type = json.dumps(payload).encode(), "application/json"

            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = handle_any  # noqa: N815

        def log_message(self, format: str, *args: Any) -> None:
            pass  # keep test output quiet

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.daemon_threads = True
    host, port = server.server_address[:2]
    info.url = f"http://{host}:{port}"
    thread = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True
    )
    thread.start()
    try:
        yield info
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
