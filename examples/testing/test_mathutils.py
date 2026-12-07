"""pytest tests for mathutils (run: pytest examples/testing)."""
from __future__ import annotations
import pytest
from mathutils import divide, is_prime


@pytest.mark.parametrize("a, b, expected", [(6, 3, 2.0), (9, 2, 4.5), (-4, 2, -2.0)])
def test_divide(a: float, b: float, expected: float) -> None:
    assert divide(a, b) == pytest.approx(expected)


def test_divide_by_zero() -> None:
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


@pytest.mark.parametrize("n, expected", [(2, True), (15, False), (17, True), (1, False)])
def test_is_prime(n: int, expected: bool) -> None:
    assert is_prime(n) is expected
