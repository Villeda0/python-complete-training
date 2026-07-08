import sys
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from infrastructure.in_memory_order_repository import (  # noqa: E402
    InMemoryOrderRepository,
)
from interfaces.notification_service import NotificationService  # noqa: E402
from use_cases.create_order import CreateOrderUseCase  # noqa: E402
from use_cases.pay_order import PayOrderUseCase  # noqa: E402


class FakeNotificationService(NotificationService):
    def __init__(self) -> None:
        self.messages: list[tuple[str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        self.messages.append((recipient, message))


def test_create_order_use_case() -> None:
    repository = InMemoryOrderRepository()
    notification_service = FakeNotificationService()

    use_case = CreateOrderUseCase(repository, notification_service)

    order = use_case.execute(
        order_id=1,
        customer_email="cliente@example.com",
        items_data=[
            {
                "product_name": "Laptop",
                "quantity": 1,
                "unit_price": "12000",
            },
            {
                "product_name": "Mouse",
                "quantity": 2,
                "unit_price": "250",
            },
        ],
    )

    assert order.total == 12500
    assert repository.get_by_id(1) == order
    assert len(notification_service.messages) == 1


def test_pay_order_use_case() -> None:
    repository = InMemoryOrderRepository()
    notification_service = FakeNotificationService()

    create_use_case = CreateOrderUseCase(repository, notification_service)
    pay_use_case = PayOrderUseCase(repository, notification_service)

    order = create_use_case.execute(
        order_id=1,
        customer_email="cliente@example.com",
        items_data=[
            {
                "product_name": "Laptop",
                "quantity": 1,
                "unit_price": "12000",
            }
        ],
    )

    paid_order = pay_use_case.execute(order.id)

    assert paid_order.status == "paid"
    assert len(notification_service.messages) == 2


def test_pay_order_not_found() -> None:
    repository = InMemoryOrderRepository()
    notification_service = FakeNotificationService()

    use_case = PayOrderUseCase(repository, notification_service)

    with pytest.raises(ValueError, match="Orden no encontrada"):
        use_case.execute(999)


def test_create_order_without_items() -> None:
    repository = InMemoryOrderRepository()
    notification_service = FakeNotificationService()

    use_case = CreateOrderUseCase(repository, notification_service)

    with pytest.raises(ValueError, match="La orden debe tener al menos un producto"):
        use_case.execute(
            order_id=1,
            customer_email="cliente@example.com",
            items_data=[],
        )
