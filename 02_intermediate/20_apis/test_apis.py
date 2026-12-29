import socket
from urllib.error import URLError

import pytest

from tools.http_server import Request, flaky, serve
from tools.loader import load

ex = load(__file__)

USERS = [{"id": 1, "name": "Ana"}, {"id": 2, "name": "Ben"}, {"id": 3, "name": "Cleo"}]


def free_port_url() -> str:
    """Return a URL where nothing is listening."""
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    return f"http://127.0.0.1:{port}/"


# ---------- build_url ----------


@pytest.mark.parametrize(
    ("base", "path", "params", "expected"),
    [
        (
            "https://api.example.com/",
            "/users",
            {"page": 2, "q": "a b"},
            "https://api.example.com/users?page=2&q=a+b",
        ),
        ("https://x.io", "users", None, "https://x.io/users"),
        ("https://x.io/", "users/", {}, "https://x.io/users/"),
        (
            "https://x.io/v1",
            "/items",
            {"tag": "a&b"},
            "https://x.io/v1/items?tag=a%26b",
        ),
    ],
)
def test_build_url(base, path, params, expected):
    assert ex.build_url(base, path, params) == expected


def test_build_url_default_params():
    assert ex.build_url("https://x.io", "/a") == "https://x.io/a"


# ---------- status_category ----------


@pytest.mark.parametrize(
    ("code", "expected"),
    [
        (100, "informational"),
        (200, "success"),
        (204, "success"),
        (301, "redirect"),
        (404, "client error"),
        (429, "client error"),
        (500, "server error"),
        (599, "server error"),
    ],
)
def test_status_category(code, expected):
    assert ex.status_category(code) == expected


@pytest.mark.parametrize("code", [0, 99, 600, -200])
def test_status_category_invalid(code):
    with pytest.raises(ValueError):
        ex.status_category(code)


# ---------- auth_headers ----------


def test_auth_headers():
    assert ex.auth_headers("abc") == {
        "Authorization": "Bearer abc",
        "Accept": "application/json",
    }


@pytest.mark.parametrize("token", ["", "   "])
def test_auth_headers_empty(token):
    with pytest.raises(ValueError):
        ex.auth_headers(token)


# ---------- get_json ----------


def test_get_json():
    with serve({"/users/1": (200, USERS[0])}) as server:
        assert ex.get_json(server.url + "/users/1") == {"id": 1, "name": "Ana"}
        assert server.requests[0].method == "GET"
        assert server.requests[0].headers.get("Accept") == "application/json"


def test_get_json_list():
    with serve({"/users": (200, USERS)}) as server:
        assert ex.get_json(server.url + "/users") == USERS


@pytest.mark.parametrize("status", [400, 404, 500, 503])
def test_get_json_error_status(status):
    with serve({"/bad": (status, {"error": "nope"})}) as server:
        with pytest.raises(ex.ApiError) as info:
            ex.get_json(server.url + "/bad")
    assert info.value.status == status


def test_get_json_no_server():
    with pytest.raises(URLError):
        ex.get_json(free_port_url(), timeout=2)


# ---------- post_json ----------


def test_post_json():
    def create(request: Request) -> tuple[int, object]:
        return 201, {"id": 7, **request.json()}

    with serve({"/users": create}) as server:
        reply = ex.post_json(server.url + "/users", {"name": "Ana"})
        sent = server.requests[0]
    assert reply == {"id": 7, "name": "Ana"}
    assert sent.method == "POST"
    assert sent.headers.get("Content-Type") == "application/json"
    assert sent.json() == {"name": "Ana"}


def test_post_json_error():
    with serve({"/users": (422, {"error": "invalid"})}) as server:
        with pytest.raises(ex.ApiError) as info:
            ex.post_json(server.url + "/users", {})
    assert info.value.status == 422


# ---------- extract_users ----------


def test_extract_users():
    payload = {
        "data": {
            "users": [
                {"name": "Ana", "contact": {"email": "a@x.io"}},
                {"name": "Ben", "contact": {}},
                {"name": "Cleo"},
                {"name": "Dan", "contact": {"email": "d@x.io", "phone": "1"}},
                {"name": "Eve", "contact": None},
            ]
        }
    }
    assert ex.extract_users(payload) == [("Ana", "a@x.io"), ("Dan", "d@x.io")]


@pytest.mark.parametrize("payload", [{}, {"data": {}}, {"data": {"users": []}}])
def test_extract_users_empty(payload):
    assert ex.extract_users(payload) == []


# ---------- fetch_all_pages ----------


def paged_routes(base_url_holder: list[str]) -> dict:
    def page(request: Request) -> tuple[int, object]:
        number = int(request.query.get("page", "1"))
        items = USERS[(number - 1) * 2 : number * 2]
        if number * 2 >= len(USERS):
            next_link = None
        elif number == 1:
            next_link = "/users?page=2"  # relative link
        else:
            next_link = f"{base_url_holder[0]}/users?page={number + 1}"
        return 200, {"items": items, "next": next_link}

    return {"/users": page}


def test_fetch_all_pages():
    holder: list[str] = []
    with serve(paged_routes(holder)) as server:
        holder.append(server.url)
        assert ex.fetch_all_pages(server.url + "/users") == USERS
        assert server.count("/users") == 2


def test_fetch_all_pages_single_page():
    with serve({"/one": (200, {"items": [1, 2], "next": None})}) as server:
        assert ex.fetch_all_pages(server.url + "/one") == [1, 2]


def test_fetch_all_pages_loop_protection():
    with serve({"/loop": (200, {"items": [1], "next": "/loop"})}) as server:
        with pytest.raises(RuntimeError):
            ex.fetch_all_pages(server.url + "/loop", max_pages=5)
        assert server.count("/loop") == 5


# ---------- get_with_retry ----------


def test_get_with_retry_recovers():
    waits: list[float] = []
    with serve({"/flaky": flaky(2, (200, {"ok": True}))}) as server:
        result = ex.get_with_retry(server.url + "/flaky", sleep=waits.append)
        assert server.count("/flaky") == 3
    assert result == {"ok": True}
    assert waits == pytest.approx([0.1, 0.2])


def test_get_with_retry_gives_up():
    waits: list[float] = []
    with serve({"/down": (503, {"error": "down"})}) as server:
        with pytest.raises(ex.ApiError) as info:
            ex.get_with_retry(
                server.url + "/down", retries=3, backoff=1, sleep=waits.append
            )
        assert server.count("/down") == 4
    assert info.value.status == 503
    assert waits == [1, 2, 4]


def test_get_with_retry_does_not_retry_client_errors():
    waits: list[float] = []
    with serve({"/missing": (404, {"error": "missing"})}) as server:
        with pytest.raises(ex.ApiError):
            ex.get_with_retry(server.url + "/missing", sleep=waits.append)
        assert server.count("/missing") == 1
    assert waits == []


def test_get_with_retry_connection_errors(monkeypatch):
    calls: list[str] = []

    def no_connection(url: str, timeout: float = 5.0) -> object:
        calls.append(url)
        raise URLError("connection refused")

    monkeypatch.setattr(ex, "get_json", no_connection)
    waits: list[float] = []
    with pytest.raises(URLError):
        ex.get_with_retry("http://example.invalid/", retries=2, sleep=waits.append)
    assert len(calls) == 3
    assert waits == pytest.approx([0.1, 0.2])


def test_get_with_retry_zero_retries():
    waits: list[float] = []
    with serve({"/down": (500, {})}) as server:
        with pytest.raises(ex.ApiError):
            ex.get_with_retry(server.url + "/down", retries=0, sleep=waits.append)
    assert waits == []
