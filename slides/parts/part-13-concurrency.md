# XIV. Subprocesses and concurrency

## Running external programs {.dense}

The modern, high-level API is **`subprocess.run()`**. Pass the command as a
**list of arguments** (no shell parsing, no injection risk).

```python
import subprocess

result = subprocess.run(
    ["ls", "-l", "/tmp"],
    capture_output=True,   # grab stdout/stderr
    text=True,             # decode bytes -> str (was universal_newlines)
    check=True,            # raise CalledProcessError on non-zero exit
)
print(result.returncode)   # 0
print(result.stdout)       # the captured output
```

::: tip
Prefer a list over a string. Use `shell=True` only when you truly need shell
features — and never with untrusted input.
:::

## Streaming with Popen {.dense}

`subprocess.run()` waits for the process to finish. For **streaming** or
interacting with a long-running process, use `Popen` directly.

```python
from subprocess import Popen, PIPE

cmd = ["diff", "new_dir", "old_dir"]
with Popen(cmd, stdout=PIPE, stderr=PIPE, text=True) as proc:
    out, err = proc.communicate()   # read both streams to completion
    print(out)
    if err:
        print("stderr:", err)
```

This replaces the 2012-era pattern that opened a file descriptor and called
`Popen(...).communicate()[1]` manually.

## The Global Interpreter Lock (GIL) {.dense}

CPython protects its internals with a **GIL**: only **one thread runs Python
bytecode at a time**.

- **CPU-bound** work (number crunching) does **not** speed up with threads —
  they take turns on the one lock. Use **processes** instead.
- **I/O-bound** work (network, disk) *does* benefit: a thread releases the GIL
  while it waits, letting others run.

::: tip
**Python 3.13** ships an experimental **free-threaded** (no-GIL) build. It is
opt-in and still maturing; the GIL model above remains the default.
:::

::: warn
Rule of thumb: **threads for I/O-bound, processes (or `asyncio`) for the rest.**
:::

## Threads {.dense}

A thread runs a function "in parallel" with the main program. Create one with
`threading.Thread`, then `start()` it and `join()` to wait.

```python
import threading

def worker(name: str, n: int) -> None:
    total = sum(i * i for i in range(n))
    print(f"{name}: {total}")

t = threading.Thread(target=worker, args=("sq", 1000))
t.start()      # runs worker() in a new thread
t.join()       # block until it finishes
```

## Threads: protecting shared state {.dense}

Shared mutable state needs a **lock**, or updates race and corrupt each other.

```python
import threading

counter = 0
lock = threading.Lock()

def bump(times: int) -> None:
    global counter
    for _ in range(times):
        with lock:          # only one thread in this block at a time
            counter += 1

threads = [threading.Thread(target=bump, args=(100_000,)) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print(counter)              # 400000, reliably — without the lock, it varies
```

## Thread-safe patterns {.xdense}

The GIL does **not** make `counter += 1` atomic — it is a read-modify-write, so
threads lose updates. Make shared state safe, or don't share it.

::: columns
::: column
**Guard it with a lock**
```python
lock = threading.Lock()
with lock:
    shared.value += 1   # critical section
# threading.RLock = reentrant lock
```
**Share by messaging — `queue.Queue`**
```python
q: queue.Queue[int] = queue.Queue()
q.put(item)             # producer
item = q.get()          # consumer
q.task_done()           # Queue is internally locked
```
:::
::: column
**Other primitives** (`threading`)
```python
threading.Event()       # one-shot flag
threading.Semaphore(n)  # limit N users
threading.Condition()   # wait/notify
threading.Barrier(n)    # rendezvous
threading.local()       # per-thread data
```
:::
:::

::: tip
Easiest safety: avoid shared mutable state. Prefer **immutable** data, a
**`Queue`** for hand-off, or **`ProcessPoolExecutor`** (separate memory). Full
runnable demo of the race and the fix: `examples/concurrency/threadsafe.py`.
:::

## High-level: concurrent.futures {.dense}

`concurrent.futures` hides thread/process management behind one API. Pick the
pool to match the workload.

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

urls = ["https://a", "https://b", "https://c"]

# I/O-bound: threads
with ThreadPoolExecutor(max_workers=8) as pool:
    pages = list(pool.map(fetch, urls))

# CPU-bound: separate processes sidestep the GIL
with ProcessPoolExecutor() as pool:
    results = list(pool.map(heavy_compute, data))
```

`submit()` returns a `Future`; `map()` keeps input order and collects results.

## Multiprocessing {.dense}

For CPU-bound work, `multiprocessing` runs code in **separate interpreters**
(each with its own GIL) — true parallelism across cores.

```python
from multiprocessing import Pool

def square(x: int) -> int:
    return x * x

if __name__ == "__main__":          # required guard on Windows/macOS spawn
    with Pool(processes=4) as pool:
        print(pool.map(square, range(10)))
        # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

::: tip
Processes don't share memory: arguments and results are **pickled** and copied.
Keep the data passed across the boundary small.
:::

## asyncio — cooperative concurrency {.dense}

`asyncio` runs **thousands of I/O tasks** on a single thread using
`async`/`await` (PEP 492). Tasks yield control at each `await`.

```python
import asyncio

async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)        # non-blocking wait
    return f"{name} done"

async def main() -> None:
    results = await asyncio.gather(
        fetch("a", 1.0),
        fetch("b", 0.5),
    )
    print(results)        # ['a done', 'b done'] — ~1s total, not 1.5s

asyncio.run(main())
```

::: tip
Use `asyncio` for **many concurrent I/O operations** (web servers, scrapers,
clients). For CPU-bound work it does not help — reach for processes.
:::
