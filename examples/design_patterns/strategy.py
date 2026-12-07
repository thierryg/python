"""Strategy pattern — the pythonic form: a strategy is just a function."""
from __future__ import annotations
from collections.abc import Callable

Strategy = Callable[[list[int]], list[int]]


def by_value(xs: list[int]) -> list[int]:
    return sorted(xs)


def by_abs(xs: list[int]) -> list[int]:
    return sorted(xs, key=abs)


def process(data: list[int], strategy: Strategy) -> list[int]:
    return strategy(data)


if __name__ == "__main__":
    data = [3, -1, -4, 2]
    print(process(data, by_value))
    print(process(data, by_abs))
