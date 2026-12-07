"""concurrent.futures: a thread pool for I/O-bound work."""
from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor
import time


def fetch(n: int) -> int:
    time.sleep(0.05)          # simulate I/O latency
    return n * n


if __name__ == "__main__":
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(fetch, range(16)))
    print(results)
    print(f"{time.perf_counter() - start:.3f}s")
