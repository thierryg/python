"""Peek at the bytecode CPython runs, with the dis module."""
from __future__ import annotations
import dis


def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    dis.dis(add)
    print("magic/opcodes are CPython-version specific; .pyc is not native code")
