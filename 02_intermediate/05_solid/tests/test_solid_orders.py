import sys
from decimal import Decimal
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from solid_orders import (  # noqa: E402
    InMemoryOrderRepository,
    NoDiscount,
    NotificationService,
    Order,
    OrderItem,
    OrderService,
    PercentageDiscount,
)


class FakeNotificationService(NotificationService):
    def __init__(self) -> None:
        self.sent_messages: list[tuple[str, str]] = []

    def send(self, email: str, message: str) -> None:
        self.sent_messages.append((email, message))


def test_order_total() -> None:
    order = Order(
        customer_email="cliente@example.com",
        items=[
            OrderItem("Laptop", 1, Decimal("12000")),
            OrderItem("Mouse", 2, Decimal("250")),
        ],
    )

    assert order.total == Decimal("12500.00")


def test_no_discount() -> None:
    discount = NoDiscount()

    result = discount.apply(Decimal("1000"))

    assert result == Decimal("1000")


def test_percentage_discount() -> None:
    discount = PercentageDiscount(Decimal("10"))

    result = discount.apply(Decimal("1000"))

    assert result == Decimal("900")


def test_percentage_discount_invalid_value() -> None:
    with pytest.raises(ValueError, match="El porcentaje debe estar entre 0 y 100"):
        PercentageDiscount(Decimal("150"))


def test_process_order() -> None:
    repository = InMemoryOrderRepository()
    notification_service = FakeNotificationService()
    discount_strategy = PercentageDiscount(Decimal("10"))

    service = OrderService(
        repository=repository,
        notification_service=notification_service,
        discount_strategy=discount_strategy,
    )

    order = Order(
        customer_email="cliente@example.com",
        items=[
            OrderItem("Laptop", 1, Decimal("12000")),
            OrderItem("Mouse", 2, Decimal("250")),
        ],
    )

    total = service.process_order(order)

    assert total == Decimal("11250.000")
    assert len(repository.orders) == 1
    assert len(notification_service.sent_messages) == 1
    assert notification_service.sent_messages[0][0] == "cliente@example.com"


def test_process_order_without_items() -> None:
    repository = InMemoryOrderRepository()
    notification_service = FakeNotificationService()
    discount_strategy = NoDiscount()

    service = OrderService(
        repository=repository,
        notification_service=notification_service,
        discount_strategy=discount_strategy,
    )

    order = Order(customer_email="cliente@example.com", items=[])

    with pytest.raises(ValueError, match="La orden debe tener al menos un producto"):
        service.process_order(order)
