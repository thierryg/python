"""Type hints (PEP 484). Not enforced at runtime — checked by mypy/pyright."""
from __future__ import annotations
from collections.abc import Iterable


def mean(values: Iterable[float]) -> float:
    values = list(values)
    if not values:
        raise ValueError("empty input")
    return sum(values) / len(values)


def first(items: list[int], default: int | None = None) -> int | None:
    return items[0] if items else default


if __name__ == "__main__":
    print(mean([1, 2, 3, 4]))
    print(first([], default=-1))
