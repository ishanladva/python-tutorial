"""Examples for topic 20: APIs.

Run this file with: python examples.py

These examples do not need the internet. They start a tiny fake API on your
own computer first. It runs in a background thread; you will learn about
threads in topic 21.
"""

import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urljoin, urlsplit
from urllib.request import Request, urlopen

# ---------- A fake API server (just for these examples) ----------

USERS = [{"id": 1, "name": "Ana"}, {"id": 2, "name": "Ben"}, {"id": 3, "name": "Cleo"}]


class FakeApi(BaseHTTPRequestHandler):
    def send_json(self, status: int, data: Any) -> None:
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802 (name required by http.server)
        parts = urlsplit(self.path)
        query = parse_qs(parts.query)
        if parts.path == "/users":
            page = int(query.get("page", ["1"])[0])
            items = USERS[(page - 1) * 2 : page * 2]
            next_link = f"/users?page={page + 1}" if page * 2 < len(USERS) else None
            self.send_json(200, {"items": items, "next": next_link})
        elif parts.path == "/me":
            token = self.headers.get("Authorization", "")
            if token == "Bearer demo-token":
                self.send_json(200, {"name": "Ana"})
            else:
                self.send_json(401, {"error": "unauthorised"})
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length))
        self.send_json(201, {"id": len(USERS) + 1, **data})

    def log_message(self, format: str, *args: Any) -> None:
        pass  # keep the output clean


server = ThreadingHTTPServer(("127.0.0.1", 0), FakeApi)
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{server.server_address[1]}"
print("Fake API running at", BASE)

# ---------- Building URLs ----------

print(urlencode({"q": "ana lee", "page": 2}))
print(urljoin(BASE + "/users?page=1", "/users?page=2"))

# ---------- GET ----------

request = Request(BASE + "/users?" + urlencode({"page": 1}))
request.add_header("Accept", "application/json")
with urlopen(request, timeout=5) as response:
    print("Status:", response.status)
    print("Content-Type:", response.headers["Content-Type"])
    page = json.load(response)
print("Page 1:", page)

# ---------- POST with a JSON body ----------

body = json.dumps({"name": "Dan"}).encode("utf-8")
request = Request(
    BASE + "/users",
    data=body,
    method="POST",
    headers={"Content-Type": "application/json", "Accept": "application/json"},
)
with urlopen(request, timeout=5) as response:
    print("Created:", response.status, json.load(response))

# ---------- Authentication from an environment variable ----------

token = os.environ.get("EXAMPLE_API_TOKEN", "demo-token")  # never hard-code real keys
request = Request(BASE + "/me", headers={"Authorization": f"Bearer {token}"})
with urlopen(request, timeout=5) as response:
    print("Me:", json.load(response))

# ---------- Errors ----------

try:
    urlopen(BASE + "/missing", timeout=5)
except HTTPError as error:
    print("HTTPError:", error.code, error.reason, json.load(error))

try:
    urlopen(Request(BASE + "/me", headers={"Authorization": "Bearer wrong"}), timeout=5)
except HTTPError as error:
    print("HTTPError:", error.code, error.reason)

try:
    urlopen("http://127.0.0.1:1/", timeout=2)  # nothing listens on port 1
except URLError as error:
    print("URLError:", type(error.reason).__name__)

# ---------- Following pagination links ----------

url: str | None = BASE + "/users"
everyone: list[dict[str, Any]] = []
while url is not None:
    with urlopen(url, timeout=5) as response:
        page = json.load(response)
    everyone.extend(page["items"])
    url = urljoin(url, page["next"]) if page["next"] else None
print("All users:", [user["name"] for user in everyone])

server.shutdown()
server.server_close()
