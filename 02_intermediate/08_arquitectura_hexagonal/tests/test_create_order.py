import sys
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from adapters.in_memory_order_repository import InMemoryOrderRepository  # noqa: E402
from application.create_order import CreateOrderUseCase  # noqa: E402
from ports.notification_service import NotificationService  # noqa: E402


class FakeNotificationService(NotificationService):
    def __init__(self) -> None:
        self.messages: list[tuple[str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        self.messages.append((recipient, message))


def test_create_order_use_case() -> None:
    repository = InMemoryOrderRepository()
    notification_service = FakeNotificationService()

    use_case = CreateOrderUseCase(
        repository=repository,
        notification_service=notification_service,
    )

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

    saved_order = repository.get_by_id(1)

    assert order.total == 12500
    assert saved_order == order
    assert len(notification_service.messages) == 1
    assert notification_service.messages[0][0] == "cliente@example.com"


def test_create_order_without_items() -> None:
    repository = InMemoryOrderRepository()
    notification_service = FakeNotificationService()

    use_case = CreateOrderUseCase(
        repository=repository,
        notification_service=notification_service,
    )

    with pytest.raises(ValueError, match="La orden debe tener al menos un producto"):
        use_case.execute(
            order_id=1,
            customer_email="cliente@example.com",
            items_data=[],
        )


def test_mark_order_as_paid() -> None:
    repository = InMemoryOrderRepository()
    notification_service = FakeNotificationService()

    use_case = CreateOrderUseCase(
        repository=repository,
        notification_service=notification_service,
    )

    order = use_case.execute(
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

    order.mark_as_paid()

    assert order.status == "paid"
