from dataclasses import dataclass
from decimal import Decimal


@dataclass
class OrderItem:
    product_name: str
    quantity: int
    unit_price: Decimal

    @property
    def subtotal(self) -> Decimal:
        if self.quantity <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")

        if self.unit_price <= Decimal("0"):
            raise ValueError("El precio unitario debe ser mayor a cero")

        return self.quantity * self.unit_price


@dataclass
class Order:
    id: int
    customer_email: str
    items: list[OrderItem]
    status: str = "created"

    @property
    def total(self) -> Decimal:
        if not self.items:
            raise ValueError("La orden debe tener al menos un producto")

        return sum((item.subtotal for item in self.items), Decimal("0.00"))

    def mark_as_paid(self) -> None:
        if self.status != "created":
            raise ValueError("Solo una orden creada puede pagarse")

        self.status = "paid"

    def cancel(self) -> None:
        if self.status == "paid":
            raise ValueError("No se puede cancelar una orden pagada")

        self.status = "cancelled"
