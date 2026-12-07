"""A tiny module under test."""
from __future__ import annotations


def divide(a: float, b: float) -> float:
    """Return a / b.

    >>> divide(6, 3)
    2.0
    """
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n**0.5) + 1))
