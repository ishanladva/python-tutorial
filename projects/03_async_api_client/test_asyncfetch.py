import asyncio
import json
import threading
import time
import tomllib
from pathlib import Path

import pytest

from tools.http_server import delayed, flaky, serve
from tools.loader import load

af = load(__file__, learner="src/asyncfetch.py", solution="solutions/asyncfetch.py")

HERE = Path(__file__).parent


def make_tracker(seconds: float):
    """A route that records how many requests run at the same time."""
    state = {"running": 0, "most": 0}
    lock = threading.Lock()

    def handler(request):
        with lock:
            state["running"] += 1
            state["most"] = max(state["most"], state["running"])
        time.sleep(seconds)
        with lock:
            state["running"] -= 1
        return 200, {"path": request.path}

    return handler, state


def routes():
    return {
        "/ok": (200, {"id": 1, "name": "Ana"}),
        "/list": (200, [1, 2, 3]),
        "/slow": delayed(0.3, (200, {"slow": True})),
        "/error": (500, {"error": "boom"}),
        "/missing": (404, {"error": "missing"}),
        "/text": (200, "not json"),
        "/flaky": flaky(2, (200, {"ok": True})),
        "/rate": flaky(1, (200, {"ok": True}), status=429),
    }


@pytest.fixture
def server():
    with serve(routes()) as running:
        yield running


def run(coro):
    return asyncio.run(coro)


# ---------- FetchError and FetchResult (given) ----------


def test_fetch_error_retryable():
    assert af.FetchError("x").retryable
    assert af.FetchError("x", 503).retryable
    assert af.FetchError("x", 429).retryable
    assert not af.FetchError("x", 404).retryable


def test_fetch_result_ok():
    assert af.FetchResult("u").ok
    assert not af.FetchResult("u", error="boom").ok


# ---------- get_json_blocking ----------


def test_get_json_blocking(server):
    assert af.get_json_blocking(server.url + "/ok", 5) == (
        200,
        {"id": 1, "name": "Ana"},
    )
    headers = server.requests[0].headers
    assert headers.get("Accept") == "application/json"
    assert headers.get("User-Agent", "").startswith("asyncfetch/")


@pytest.mark.parametrize(("path", "status"), [("/error", 500), ("/missing", 404)])
def test_get_json_blocking_http_errors(server, path, status):
    with pytest.raises(af.FetchError) as info:
        af.get_json_blocking(server.url + path, 5)
    assert info.value.status == status


def test_get_json_blocking_not_json(server):
    with pytest.raises(af.FetchError) as info:
        af.get_json_blocking(server.url + "/text", 5)
    assert info.value.status == 200
    assert "JSON" in str(info.value)


def test_get_json_blocking_timeout(server):
    with pytest.raises(af.FetchError) as info:
        af.get_json_blocking(server.url + "/slow", 0.05)
    assert info.value.status is None
    assert info.value.retryable


# ---------- fetch_json ----------


def test_fetch_json(server):
    assert run(af.fetch_json(server.url + "/list")) == (200, [1, 2, 3])


def test_fetch_json_runs_concurrently(server):
    async def main():
        start = time.perf_counter()
        await asyncio.gather(*(af.fetch_json(server.url + "/slow") for _ in range(4)))
        return time.perf_counter() - start

    assert run(main()) < 0.9


# ---------- fetch_with_retry ----------


def test_fetch_with_retry_success(server):
    result = run(af.fetch_with_retry(server.url + "/ok"))
    assert result.ok
    assert (result.status, result.data, result.attempts) == (
        200,
        {"id": 1, "name": "Ana"},
        1,
    )
    assert result.elapsed > 0


def test_fetch_with_retry_recovers_with_backoff(server):
    waits: list[float] = []

    async def fake_sleep(seconds: float) -> None:
        waits.append(seconds)

    result = run(
        af.fetch_with_retry(
            server.url + "/flaky", retries=3, backoff=0.5, sleep=fake_sleep
        )
    )
    assert result.ok
    assert result.data == {"ok": True}
    assert result.attempts == 3
    assert waits == [0.5, 1.0]


def test_fetch_with_retry_retries_429(server):
    result = run(af.fetch_with_retry(server.url + "/rate", retries=1, backoff=0))
    assert result.ok
    assert result.attempts == 2


def test_fetch_with_retry_gives_up(server):
    result = run(af.fetch_with_retry(server.url + "/error", retries=2, backoff=0))
    assert not result.ok
    assert result.status == 500
    assert result.attempts == 3
    assert server.count("/error") == 3
    assert "500" in result.error


def test_fetch_with_retry_does_not_retry_404(server):
    result = run(af.fetch_with_retry(server.url + "/missing", retries=3, backoff=0))
    assert not result.ok
    assert result.status == 404
    assert result.attempts == 1


def test_fetch_with_retry_never_raises(server):
    result = run(af.fetch_with_retry(server.url + "/text", retries=0))
    assert not result.ok
    assert result.data is None


# ---------- fetch_many ----------


def test_fetch_many_keeps_order(server):
    urls = [server.url + p for p in ["/slow", "/ok", "/missing", "/list"]]
    results = run(af.fetch_many(urls, retries=0))
    assert [r.url for r in results] == urls
    assert [r.ok for r in results] == [True, True, False, True]


def test_fetch_many_respects_concurrency():
    handler, state = make_tracker(0.15)
    with serve({"/track": handler}) as running:
        urls = [running.url + "/track"] * 8
        start = time.perf_counter()
        results = run(af.fetch_many(urls, concurrency=3, retries=0))
        elapsed = time.perf_counter() - start
    assert all(r.ok for r in results)
    assert state["most"] == 3
    assert elapsed < 2.0


def test_fetch_many_empty():
    assert run(af.fetch_many([])) == []


def test_fetch_many_invalid_concurrency():
    with pytest.raises(ValueError):
        run(af.fetch_many(["http://x"], concurrency=0))


# ---------- summarize, format_report, read_urls ----------


def test_summarize():
    results = [
        af.FetchResult("a", 200, {}, None, 1, 0.2),
        af.FetchResult("b", 500, None, "HTTP 500", 3, 0.4),
    ]
    assert af.summarize(results) == {
        "total": 2,
        "ok": 1,
        "failed": 1,
        "average_seconds": 0.3,
    }


def test_summarize_empty():
    assert af.summarize([]) == {
        "total": 0,
        "ok": 0,
        "failed": 0,
        "average_seconds": 0.0,
    }


def test_format_report():
    results = [
        af.FetchResult("http://a", 200, {}, None, 1, 0.1),
        af.FetchResult("http://b", None, None, "connection failed: refused", 3, 0.1),
    ]
    assert af.format_report(results) == (
        "OK 200 http://a\nFAIL - http://b (connection failed: refused)\n1/2 succeeded"
    )


def test_read_urls(tmp_path):
    path = tmp_path / "urls.txt"
    path.write_text(
        "# my urls\nhttp://a\n\n  http://b  \n# http://c\n", encoding="utf-8"
    )
    assert af.read_urls(path) == ["http://a", "http://b"]


# ---------- main (the command line) ----------


def test_main_success(server, capsys, tmp_path):
    output = tmp_path / "results.json"
    code = af.main([server.url + "/ok", server.url + "/list", "-o", str(output)])
    out = capsys.readouterr().out
    assert code == 0
    assert out.splitlines()[-1] == "2/2 succeeded"
    saved = json.loads(output.read_text(encoding="utf-8"))
    assert [item["data"] for item in saved] == [{"id": 1, "name": "Ana"}, [1, 2, 3]]
    assert set(saved[0]) == {"url", "status", "data", "error", "attempts", "elapsed"}


def test_main_failure_exit_code(server, capsys):
    code = af.main([server.url + "/missing", "--retries", "0"])
    out = capsys.readouterr().out
    assert code == 1
    assert out.startswith(f"FAIL 404 {server.url}/missing")


def test_main_reads_file(server, capsys, tmp_path):
    path = tmp_path / "urls.txt"
    path.write_text(f"{server.url}/ok\n{server.url}/list\n", encoding="utf-8")
    assert af.main(["--file", str(path), "-c", "1"]) == 0
    assert "2/2 succeeded" in capsys.readouterr().out


@pytest.mark.parametrize(
    "argv", [[], ["http://x", "-c", "0"], ["http://x", "-r", "-1"]]
)
def test_main_usage_errors(argv):
    with pytest.raises(SystemExit) as info:
        af.main(argv)
    assert info.value.code == 2


def test_main_version(capsys):
    with pytest.raises(SystemExit):
        af.main(["--version"])
    assert capsys.readouterr().out.strip() == f"asyncfetch {af.__version__}"


# ---------- Packaging ----------


def test_pyproject_declares_the_tool():
    with open(HERE / "pyproject.toml", "rb") as file:
        config = tomllib.load(file)
    assert config["project"]["name"] == "asyncfetch"
    assert config["project"]["scripts"] == {"asyncfetch": "asyncfetch:main"}
    assert config["tool"]["setuptools"]["py-modules"] == ["asyncfetch"]
    assert (HERE / "src" / "asyncfetch.py").exists()


def test_version_matches_pyproject():
    with open(HERE / "pyproject.toml", "rb") as file:
        version = tomllib.load(file)["project"]["version"]
    assert af.__version__ == version
