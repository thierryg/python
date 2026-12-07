"""f-strings: the primary way to format text in modern Python (PEP 498)."""
from __future__ import annotations
import math


def report(name: str, score: float) -> str:
    return f"{name:<10} {score:6.2f}  ({score/100:.0%})"


if __name__ == "__main__":
    print(report("alice", 92.5))
    print(report("bob", 7.3))
    pi = math.pi
    print(f"{pi:.4f}")        # fixed
    print(f"{pi:.3e}")        # exponential
    print(f"{255:#x}")        # hex
    x = 42
    print(f"{x=}")            # self-documenting (3.8+)
