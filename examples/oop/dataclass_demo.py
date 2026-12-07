"""Dataclasses (PEP 557): typed fields, auto __init__/__repr__/__eq__."""
from __future__ import annotations
from dataclasses import dataclass, field


@dataclass(order=True)
class Product:
    name: str
    price: float
    tags: list[str] = field(default_factory=list)

    @property
    def with_vat(self) -> float:
        return round(self.price * 1.20, 2)


if __name__ == "__main__":
    a = Product("book", 10.0, ["paper"])
    b = Product("pen", 2.5)
    print(a, a.with_vat)
    print(sorted([a, b]))
