# 20 APIs

## What it is

An **API** (Application Programming Interface) is a way for programs to talk
to each other. A **web API** is a server that answers requests over
**HTTP**, the same protocol your browser uses, and usually sends data back
as **JSON** (topic 10).

Examples: a weather service, GitHub's API, a payment provider.

## Why it matters

Most modern software combines services through APIs: fetching data,
sending messages, storing files. Knowing how to call an API safely and
handle its errors is an everyday skill.

## HTTP in five minutes

A **request** has:

- a **method**: what you want to do;
- a **URL**: where, for example `https://api.example.com/users?page=2`;
- **headers**: extra information, such as `Accept: application/json` or an
  `Authorization` token;
- an optional **body**: data you send, often JSON.

| Method | Meaning |
|---|---|
| `GET` | read data |
| `POST` | create something |
| `PUT` / `PATCH` | replace / update something |
| `DELETE` | delete something |

A **response** has a **status code**, headers and a body.

| Code | Category | Common examples |
|---|---|---|
| 1xx | informational | |
| 2xx | success | 200 OK, 201 Created, 204 No Content |
| 3xx | redirect | 301 Moved Permanently, 304 Not Modified |
| 4xx | client error (your request is wrong) | 400 Bad Request, 401 Unauthorized, 404 Not Found, 429 Too Many Requests |
| 5xx | server error (the server failed) | 500 Internal Server Error, 503 Service Unavailable |

The part of a URL after `?` is the **query string**: `key=value` pairs
joined with `&`.

## Building URLs

Special characters such as spaces must be **encoded** in URLs. Let
`urllib.parse` do it:

```python
from urllib.parse import urlencode, urljoin

params = {"q": "ana lee", "page": 2}
url = "https://api.example.com/search?" + urlencode(params)
# https://api.example.com/search?q=ana+lee&page=2

print(urljoin("https://api.example.com/v1/users", "/v1/users?page=3"))
# https://api.example.com/v1/users?page=3
```

## Making a GET request

The standard library's `urllib.request` can call APIs without installing
anything:

```python
import json
from urllib.request import Request, urlopen

request = Request(
    "https://api.example.com/users/1",
    headers={"Accept": "application/json"},
)
with urlopen(request, timeout=10) as response:
    status = response.status
    data = json.load(response)
print(status, data["name"])
```

Always set a **timeout**. Without one, your program can wait forever if the
server never answers.

## Sending JSON with POST

```python
body = json.dumps({"name": "Ana"}).encode("utf-8")
request = Request(
    "https://api.example.com/users",
    data=body,
    method="POST",
    headers={"Content-Type": "application/json", "Accept": "application/json"},
)
with urlopen(request, timeout=10) as response:
    created = json.load(response)
```

## Handling errors

`urlopen` raises:

- `urllib.error.HTTPError` when the server answers with a 4xx or 5xx status.
  It has `.code` (the status) and `.reason`.
- `urllib.error.URLError` when there is no answer at all: no network, wrong
  host name, connection refused or a timeout.

`HTTPError` is a subclass of `URLError`, so catch it first:

```python
from urllib.error import HTTPError, URLError

try:
    with urlopen(request, timeout=10) as response:
        data = json.load(response)
except HTTPError as error:
    print("Server said", error.code, error.reason)
except URLError as error:
    print("Could not reach the server:", error.reason)
```

A good pattern is to turn these into your **own** exception type, so the
rest of your program does not depend on `urllib` details.

## Authentication and secrets

Most APIs need a **token** or **API key**, usually sent in a header:

```python
headers = {"Authorization": f"Bearer {token}"}
```

**Never** write a token into your code or commit it to git. Read it from an
**environment variable**:

```python
import os

token = os.environ["WEATHER_API_TOKEN"]
```

## Pagination

APIs return big lists in **pages**. A common style is a `next` link:

```json
{"items": [1, 2, 3], "next": "/users?page=2"}
```

Keep requesting `next` until it is `null`, and add a safety limit so a bug
cannot loop forever.

## Retries and backoff

Networks fail. For **temporary** errors (5xx codes, 429 and connection
problems), it is reasonable to try again after a short wait. Wait longer
each time; this is called **exponential backoff**: 0.5 s, 1 s, 2 s, ...

Do **not** retry 4xx errors such as 400 or 404: the request itself is wrong,
so it will fail again.

## Third-party libraries

`urllib` is enough to learn the ideas. Real projects often use:

- **requests**: the classic, friendly HTTP library;
- **httpx**: similar to requests, with async support (topic 22).

They handle many details (sessions, redirects, retries) for you.

## Common mistakes

- **No timeout.** The program hangs when a server is slow.
- **Not checking the status code** or ignoring errors.
- **Building URLs with string concatenation** and forgetting to encode
  special characters. Use `urlencode`.
- **Hard-coding API keys.** Use environment variables.
- **Retrying everything,** including 4xx errors, or retrying without a wait.
- **Calling a real API in tests.** Tests become slow and flaky. Use a local
  fake server or a mock.

## Best practices

- Wrap API calls in small functions that return plain Python data.
- Set timeouts, handle errors and raise clear custom exceptions.
- Respect rate limits and use backoff.
- Keep secrets in environment variables.
- Test against a local fake server (this topic's tests start one).

## Exercises

Open [exercises.py](exercises.py). The tests start a small local server, so
you do not need the internet. Check your work with:

```bash
pytest 02_intermediate/20_apis
```

## Interview questions

1. **What is the difference between GET and POST?**
   GET reads data and should not change anything on the server. POST sends
   data, usually to create a new resource.

2. **What do 4xx and 5xx status codes mean?**
   4xx means the client's request was wrong (bad data, not authorised, not
   found). 5xx means the server failed while handling a valid request.

3. **Why should every HTTP call have a timeout?**
   Without one, a slow or broken server can block the program forever.

4. **What is exponential backoff?**
   Waiting longer after each failed attempt (for example 1 s, 2 s, 4 s)
   before retrying, so a struggling server is not flooded.

5. **How should you store an API key?**
   Outside the code: in an environment variable or a secrets manager. Never
   commit it to version control.

## Summary

- HTTP requests have a method, URL, headers and body; responses have a
  status code.
- `urllib.parse` builds URLs; `urllib.request` sends requests.
- Always set a timeout, handle `HTTPError` and `URLError`, and decode JSON.
- Keep tokens in environment variables.
- Handle pagination and retry temporary errors with backoff.
