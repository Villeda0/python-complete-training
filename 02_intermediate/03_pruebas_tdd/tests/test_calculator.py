import sys
from decimal import Decimal
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from calculator import (  # noqa: E402
    add,
    calculate_order_total,
    divide,
    multiply,
    subtract,
)


def test_add() -> None:
    result = add(Decimal("10"), Decimal("5"))

    assert result == Decimal("15")


def test_subtract() -> None:
    result = subtract(Decimal("10"), Decimal("5"))

    assert result == Decimal("5")


def test_multiply() -> None:
    result = multiply(Decimal("10"), Decimal("5"))

    assert result == Decimal("50")


def test_divide() -> None:
    result = divide(Decimal("10"), Decimal("5"))

    assert result == Decimal("2")


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError, match="No se puede dividir entre cero"):
        divide(Decimal("10"), Decimal("0"))


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (Decimal("10"), Decimal("5"), Decimal("15")),
        (Decimal("2.5"), Decimal("2.5"), Decimal("5.0")),
        (Decimal("100"), Decimal("0"), Decimal("100")),
    ],
)
def test_add_with_parametrize(a: Decimal, b: Decimal, expected: Decimal) -> None:
    assert add(a, b) == expected


def test_calculate_order_total() -> None:
    items = [
        {
            "quantity": Decimal("1"),
            "unit_price": Decimal("12000"),
        },
        {
            "quantity": Decimal("2"),
            "unit_price": Decimal("250"),
        },
    ]

    result = calculate_order_total(items)

    assert result == Decimal("12500.00")


def test_calculate_order_total_with_invalid_quantity() -> None:
    items = [
        {
            "quantity": Decimal("0"),
            "unit_price": Decimal("12000"),
        }
    ]

    with pytest.raises(ValueError, match="La cantidad debe ser mayor a cero"):
        calculate_order_total(items)


def test_calculate_order_total_with_invalid_unit_price() -> None:
    items = [
        {
            "quantity": Decimal("1"),
            "unit_price": Decimal("0"),
        }
    ]

    with pytest.raises(ValueError, match="El precio unitario debe ser mayor a cero"):
        calculate_order_total(items)
