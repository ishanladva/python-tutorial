# 21 Concurrency

## What it is

- **Concurrency** means dealing with several tasks at once, by switching
  between them. One cook preparing three dishes is concurrent.
- **Parallelism** means doing several tasks at the same moment, on several
  CPU cores. Three cooks are parallel.

Python offers three main tools:

| Tool | Runs | Best for |
|---|---|---|
| **threads** (`threading`, `ThreadPoolExecutor`) | concurrently in one process | waiting: network, files, databases |
| **processes** (`multiprocessing`, `ProcessPoolExecutor`) | in parallel, one Python per process | heavy computation |
| **async** (`asyncio`, topic 22) | concurrently in one thread | very many network connections |

## Why it matters

Programs often wait: for a web server, a disk or a database. While one task
waits, another could run. And modern computers have many CPU cores that a
single Python process cannot fully use for computation. Concurrency makes
programs faster and more responsive.

## I/O-bound and CPU-bound work

- **I/O-bound** work spends most of its time waiting for input/output
  (downloads, file reads, database queries). Threads or async help.
- **CPU-bound** work spends its time computing (image processing, number
  crunching). Only multiple processes help, because of the GIL.

## The GIL

CPython (the standard Python) has a **Global Interpreter Lock** (GIL): only
one thread runs Python bytecode at a time. Consequences:

- Threads do **not** speed up pure-Python computation.
- Threads **do** speed up I/O-bound work, because a thread releases the GIL
  while it waits.
- Processes each have their own interpreter and GIL, so they run truly in
  parallel.

Python 3.13 introduced an optional **free-threaded** build without the GIL
(`python3.13t`), and Python 3.14 supports it officially. It is still
optional, so write code that is correct either way: protect shared data
with locks.

## Threads

```python
import threading
import time


def download(name: str) -> None:
    time.sleep(1)               # pretend to wait for the network
    print("finished", name)


threads = [threading.Thread(target=download, args=(f"file{i}",)) for i in range(3)]
for thread in threads:
    thread.start()              # begin running in the background
for thread in threads:
    thread.join()               # wait until it finishes
```

The three downloads take about 1 second in total, not 3.

## Race conditions and locks

When two threads change the same data, the result can depend on timing.
This bug is called a **race condition**:

```python
counter = 0

def increment() -> None:
    global counter
    for _ in range(100_000):
        counter += 1   # read, add, write: another thread can sneak in between
```

A **lock** lets only one thread at a time run a piece of code, called the
**critical section**:

```python
lock = threading.Lock()

def safe_increment() -> None:
    global counter
    for _ in range(100_000):
        with lock:
            counter += 1
```

Keep critical sections small. Holding two locks in different orders in two
threads can make both wait forever: a **deadlock**.

## Queues

`queue.Queue` is a thread-safe list for passing work between threads. The
**producer/consumer** pattern uses one:

```python
import queue

tasks: queue.Queue[int | None] = queue.Queue()

def worker() -> None:
    while True:
        item = tasks.get()
        if item is None:         # a "sentinel" value means: stop
            break
        print(item * 2)

thread = threading.Thread(target=worker)
thread.start()
for n in range(3):
    tasks.put(n)
tasks.put(None)
thread.join()
```

## Thread pools with `concurrent.futures`

Creating threads by hand is rarely needed. An **executor** manages a pool of
workers for you:

```python
from concurrent.futures import ThreadPoolExecutor

def fetch(url: str) -> int:
    ...

urls = ["https://a.example", "https://b.example"]
with ThreadPoolExecutor(max_workers=8) as pool:
    sizes = list(pool.map(fetch, urls))     # results in input order
```

`submit()` returns a **future**: an object that will hold the result later.

```python
from concurrent.futures import as_completed

with ThreadPoolExecutor() as pool:
    futures = [pool.submit(fetch, url) for url in urls]
    for future in as_completed(futures):     # in the order they finish
        print(future.result())               # re-raises the task's exception
```

`future.result(timeout=2)` waits at most 2 seconds and then raises
`TimeoutError`. Note: Python cannot stop a running thread from outside; a
timeout only stops **waiting** for it.

## Processes

`ProcessPoolExecutor` has the same interface, but uses separate processes:

```python
from concurrent.futures import ProcessPoolExecutor


def slow_square(n: int) -> int:
    return sum(i * i for i in range(n))


if __name__ == "__main__":
    with ProcessPoolExecutor() as pool:
        print(list(pool.map(slow_square, [10**6] * 4)))
```

Rules for processes:

- Protect the program's entry point with `if __name__ == "__main__":`. On
  Windows and macOS, each worker process re-imports your script.
- Functions and arguments are sent to workers by **pickling** (turning
  objects into bytes). Use top-level functions; lambdas and inner functions
  cannot be pickled.
- Starting processes and sending data costs time. Use processes only for
  real, heavy computation.

## Common mistakes

- **Using threads to speed up computation.** The GIL prevents it; use
  processes.
- **Sharing data without a lock.** Race conditions appear rarely and are
  hard to reproduce.
- **Forgetting `join()`** or the `with` block, so the program ends before
  the work does, or worker threads never stop.
- **Missing `if __name__ == "__main__":`** with processes.
- **Ignoring exceptions in tasks.** An exception inside a future is only
  raised when you call `result()`.

## Best practices

- Prefer `concurrent.futures` executors over raw threads and processes.
- Threads for I/O, processes for CPU, `asyncio` for many connections.
- Share as little data as possible; pass messages with queues instead.
- Always set timeouts when waiting.
- Measure first. Concurrency adds complexity; use it only when it helps.

## Exercises

Open [exercises.py](exercises.py). Check your work with:

```bash
pytest 03_advanced/21_concurrency
```

## Interview questions

1. **What is the GIL, and what does it mean for threads?**
   The Global Interpreter Lock lets only one thread execute Python bytecode
   at a time in CPython. Threads help with I/O-bound work, but not with
   CPU-bound pure-Python work.

2. **When should you use threads, and when processes?**
   Threads for I/O-bound tasks (network, disk). Processes for CPU-bound
   tasks, because each process has its own interpreter and GIL.

3. **What is a race condition, and how do you prevent it?**
   A bug where the result depends on the timing of threads that share data.
   Prevent it with locks, thread-safe structures like `queue.Queue`, or by
   not sharing mutable data.

4. **What is a future?**
   An object that represents a result that is not available yet. You can
   wait for it with `result()`, which also re-raises any exception.

5. **Why does multiprocessing code need `if __name__ == "__main__":`?**
   With the "spawn" start method (default on Windows and macOS), each
   worker imports the main module. Without the guard, every worker would
   start new workers again.

## Summary

- Concurrency switches between tasks; parallelism runs them at once.
- Because of the GIL, threads help I/O-bound work and processes help
  CPU-bound work.
- Protect shared data with locks; pass work with queues.
- `ThreadPoolExecutor` and `ProcessPoolExecutor` share one simple API:
  `map`, `submit`, futures and `as_completed`.
- Guard process code with `if __name__ == "__main__":`.
