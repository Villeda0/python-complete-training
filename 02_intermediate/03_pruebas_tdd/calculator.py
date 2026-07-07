from decimal import Decimal


def add(a: Decimal, b: Decimal) -> Decimal:
    return a + b


def subtract(a: Decimal, b: Decimal) -> Decimal:
    return a - b


def multiply(a: Decimal, b: Decimal) -> Decimal:
    return a * b


def divide(a: Decimal, b: Decimal) -> Decimal:
    if b == Decimal("0"):
        raise ValueError("No se puede dividir entre cero")

    return a / b


def calculate_order_total(items: list[dict[str, Decimal]]) -> Decimal:
    total = Decimal("0.00")

    for item in items:
        quantity = item["quantity"]
        unit_price = item["unit_price"]

        if quantity <= Decimal("0"):
            raise ValueError("La cantidad debe ser mayor a cero")

        if unit_price <= Decimal("0"):
            raise ValueError("El precio unitario debe ser mayor a cero")

        total += quantity * unit_price

    return total
