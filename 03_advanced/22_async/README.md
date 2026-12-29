# 22 Async

## What it is

**Asynchronous programming** lets one thread work on many tasks by switching
between them whenever a task has to wait. Python's tools for this are the
keywords `async` and `await` and the standard library module `asyncio`.

- A **coroutine** is a function defined with `async def`. Calling it does
  not run it; it creates a coroutine object.
- `await` runs a coroutine (or another "awaitable") and pauses the current
  coroutine until the result is ready. While it is paused, other tasks run.
- The **event loop** is the scheduler that decides which task runs next.
  `asyncio.run()` starts it.

## Why it matters

A web scraper that downloads 1,000 pages spends almost all its time waiting
for the network. With async, one thread can keep hundreds of downloads in
flight at once, using far less memory than hundreds of threads. Modern web
frameworks (FastAPI, aiohttp) and HTTP clients (httpx) are built on async.

## A first coroutine

```python
import asyncio


async def greet(name: str) -> str:
    await asyncio.sleep(1)      # wait without blocking other tasks
    return f"Hello, {name}!"


print(asyncio.run(greet("Ana")))
```

- `asyncio.run(main())` creates the event loop, runs `main()` to the end and
  closes the loop. Call it **once**, at the top of your program.
- `await` is only allowed inside `async def`.

## Running coroutines concurrently

Awaiting one after another is sequential:

```python
async def main() -> None:
    a = await greet("Ana")   # 1 s
    b = await greet("Ben")   # another 1 s -> 2 s total
```

`asyncio.gather` runs them concurrently and returns the results in order:

```python
async def main() -> None:
    a, b = await asyncio.gather(greet("Ana"), greet("Ben"))   # 1 s total
```

## Tasks

A **task** wraps a coroutine and schedules it to run in the background:

```python
async def main() -> None:
    task = asyncio.create_task(greet("Ana"))   # starts running soon
    print("doing other work...")
    result = await task                        # wait for it when needed
```

Keep a reference to every task you create, otherwise it may be lost.

### `TaskGroup` (Python 3.11+)

A **task group** starts several tasks and waits for all of them. If one
fails, the others are cancelled and the error is raised. This is called
**structured concurrency**: tasks cannot outlive the block that started
them.

```python
async def main() -> None:
    async with asyncio.TaskGroup() as group:
        t1 = group.create_task(greet("Ana"))
        t2 = group.create_task(greet("Ben"))
    print(t1.result(), t2.result())   # both finished here
```

## Timeouts and cancellation

```python
async def main() -> None:
    try:
        async with asyncio.timeout(0.5):
            await asyncio.sleep(10)
    except TimeoutError:
        print("Too slow!")
```

When a timeout expires, the waiting task is **cancelled**: an
`asyncio.CancelledError` is raised inside it at its current `await`. You can
also cancel a task yourself with `task.cancel()`. Use `try`/`finally` inside
coroutines to clean up when cancelled, and do not swallow `CancelledError`.

## Limiting concurrency

Starting 10,000 requests at once can overload a server. An
`asyncio.Semaphore` allows only a fixed number of tasks into a block at a
time:

```python
semaphore = asyncio.Semaphore(10)


async def fetch_limited(url: str) -> str:
    async with semaphore:          # at most 10 inside at once
        return await fetch(url)
```

## Queues and workers

`asyncio.Queue` works like `queue.Queue` from topic 21, but with `await`:

```python
async def worker(queue: asyncio.Queue[str]) -> None:
    while True:
        url = await queue.get()
        try:
            await fetch(url)
        finally:
            queue.task_done()
```

Start a few workers as tasks, put items in the queue, `await queue.join()`,
then cancel the workers.

## Blocking code

Async only helps if every task **awaits** while it waits. A normal blocking
call such as `time.sleep(1)` or `requests.get(...)` freezes the whole event
loop, and all other tasks stop.

Run blocking functions in a thread with `asyncio.to_thread`:

```python
import time

def blocking_work() -> str:
    time.sleep(1)
    return "done"

async def main() -> None:
    result = await asyncio.to_thread(blocking_work)
```

## Async iteration and context managers

An **async generator** uses `yield` inside `async def`. Loop over it with
`async for`:

```python
async def ticker(count: int):
    for i in range(count):
        await asyncio.sleep(0.1)
        yield i


async def main() -> None:
    async for value in ticker(3):
        print(value)
```

`async with` uses an **async context manager**, whose setup and clean-up can
await (for example, opening and closing a network connection). You can write
one with `contextlib.asynccontextmanager`.

## Async vs threads vs processes

| | async | threads | processes |
|---|---|---|---|
| Best for | many network connections | blocking I/O, simple concurrency | heavy computation |
| Switching | only at `await` | any time | n/a (parallel) |
| Cost per task | very low | medium | high |
| Needs async libraries | yes | no | no |

Because tasks switch only at `await`, async code has fewer race conditions
than threaded code. Code between two `await`s runs without interruption.

## Common mistakes

- **Forgetting `await`.** `greet("Ana")` alone creates a coroutine but never
  runs it. Python warns: "coroutine was never awaited".
- **Blocking the event loop** with `time.sleep`, `requests` or heavy
  computation. Use `asyncio.sleep`, async libraries or `to_thread`.
- **Calling `asyncio.run()` inside a running loop** (for example, inside
  another coroutine or in Jupyter). Use `await` instead.
- **Losing tasks.** A task created with `create_task` and never stored or
  awaited can disappear and hide errors. Use a `TaskGroup`.
- **Swallowing `CancelledError`.** It breaks timeouts and shutdown.

## Best practices

- Have one `async def main()` and call `asyncio.run(main())` once.
- Prefer `TaskGroup` or `gather` over loose tasks.
- Limit concurrency with a `Semaphore` and always use timeouts.
- Keep CPU-heavy work out of coroutines (use processes, topic 21).

## Exercises

Open [exercises.py](exercises.py). The tests call your coroutines with
`asyncio.run()`. Check your work with:

```bash
pytest 03_advanced/22_async
```

## Interview questions

1. **What is the difference between a coroutine and a task?**
   A coroutine object is the paused computation created by calling an
   `async def` function. A task wraps a coroutine and schedules it on the
   event loop so it runs concurrently with other tasks.

2. **What happens if you call a blocking function inside a coroutine?**
   The whole event loop stops until it returns, so no other task can run.
   Use the async version or `asyncio.to_thread`.

3. **What is the difference between `gather` and `TaskGroup`?**
   Both run awaitables concurrently. `TaskGroup` cancels the remaining tasks
   when one fails and guarantees all tasks finish inside the block.
   `gather` by default lets the others keep running.

4. **How do you limit the number of concurrent requests?**
   Use an `asyncio.Semaphore` with `async with`, or a fixed number of worker
   tasks reading from an `asyncio.Queue`.

5. **When is async a better choice than threads?**
   When you have very many concurrent I/O operations (thousands of
   connections) and async libraries are available. Async tasks are cheaper
   than threads and switch only at `await` points.

## Summary

- `async def` defines a coroutine; `await` runs it and lets others run.
- `asyncio.run(main())` starts the event loop once.
- `gather`, `create_task` and `TaskGroup` run coroutines concurrently.
- Use `asyncio.timeout`, `Semaphore`, `Queue` and `to_thread`.
- Never block the event loop.
