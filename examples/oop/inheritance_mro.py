"""Cooperative multiple inheritance with super() and the C3 MRO."""
from __future__ import annotations


class D:
    def method(self) -> None:
        print("D.method")


class B(D):
    def method(self) -> None:
        print("B.method")
        super().method()


class C(D):
    def method(self) -> None:
        print("C.method")
        super().method()


class A(B, C):
    def method(self) -> None:
        print("A.method")
        super().method()


if __name__ == "__main__":
    A().method()
    print([cls.__name__ for cls in A.__mro__])
