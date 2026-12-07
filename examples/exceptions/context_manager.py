"""Context managers: the `with` statement and writing your own."""
from __future__ import annotations
from contextlib import contextmanager
import time
from collections.abc import Iterator


@contextmanager
def timer(label: str) -> Iterator[None]:
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter() - start:.4f}s")


if __name__ == "__main__":
    with timer("work"):
        total = sum(i * i for i in range(1_000_000))
    print(total)
