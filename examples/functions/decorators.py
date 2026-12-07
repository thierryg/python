"""A decorator that memoizes, plus functools helpers."""
from __future__ import annotations
import functools
from collections.abc import Callable


def trace(func: Callable[..., int]) -> Callable[..., int]:
    @functools.wraps(func)
    def wrapper(*args: int, **kwargs: int) -> int:
        result = func(*args, **kwargs)
        print(f"{func.__name__}{args} = {result}")
        return result
    return wrapper


@trace
@functools.cache                 # built-in memoization
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


if __name__ == "__main__":
    print(fib(10))
