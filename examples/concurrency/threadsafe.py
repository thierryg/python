"""Thread-safe patterns: locks, queues, atomic primitives.

CPython's GIL does NOT make `counter += 1` atomic — it is a read-modify-write
over several bytecodes, so concurrent threads can lose updates. Protect shared
mutable state with a Lock, or avoid sharing by using a thread-safe Queue.
"""
from __future__ import annotations
import threading
import queue
import time

ITERATIONS = 20_000
THREADS = 4


# --- 1. UNSAFE: an unsynchronized read-modify-write loses updates ------------
class UnsafeCounter:
    def __init__(self) -> None:
        self.value = 0

    def increment(self) -> None:
        tmp = self.value      # read
        time.sleep(0)         # yield: lets another thread interleave here
        self.value = tmp + 1  # write back a stale value -> lost updates


# --- 2. SAFE: a Lock makes the critical section mutually exclusive -----------
class SafeCounter:
    def __init__(self) -> None:
        self.value = 0
        self._lock = threading.Lock()

    def increment(self) -> None:
        with self._lock:      # only one thread at a time in this block
            self.value += 1


def hammer(counter: UnsafeCounter | SafeCounter) -> None:
    for _ in range(ITERATIONS):
        counter.increment()


def run(counter: UnsafeCounter | SafeCounter) -> int:
    threads = [threading.Thread(target=hammer, args=(counter,)) for _ in range(THREADS)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return counter.value


# --- 3. SAFE by design: Queue is thread-safe, no explicit lock needed --------
def producer_consumer() -> int:
    q: queue.Queue[int | None] = queue.Queue()
    received: list[int] = []
    lock = threading.Lock()

    def consumer() -> None:
        while True:
            item = q.get()
            if item is None:          # sentinel = stop
                q.task_done()
                break
            with lock:
                received.append(item)
            q.task_done()

    workers = [threading.Thread(target=consumer) for _ in range(4)]
    for w in workers:
        w.start()
    for i in range(1000):
        q.put(i)
    for _ in workers:
        q.put(None)                   # one sentinel per worker
    for w in workers:
        w.join()
    return len(received)


if __name__ == "__main__":
    expected = THREADS * ITERATIONS
    unsafe = run(UnsafeCounter())
    safe = run(SafeCounter())
    print(f"expected       : {expected}")
    print(f"unsafe counter : {unsafe}  (lost {expected - unsafe} updates to the race)")
    print(f"safe counter   : {safe}  ({'correct' if safe == expected else 'WRONG'})")
    print(f"queue consumed : {producer_consumer()} items")
