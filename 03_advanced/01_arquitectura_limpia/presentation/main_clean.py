import sys
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from infrastructure.console_notification_service import (  # noqa: E402
    ConsoleNotificationService,
)
from infrastructure.in_memory_order_repository import (  # noqa: E402
    InMemoryOrderRepository,
)
from use_cases.create_order import CreateOrderUseCase  # noqa: E402
from use_cases.pay_order import PayOrderUseCase  # noqa: E402


def main() -> None:
    repository = InMemoryOrderRepository()
    notification_service = ConsoleNotificationService()

    create_order_use_case = CreateOrderUseCase(
        repository=repository,
        notification_service=notification_service,
    )

    pay_order_use_case = PayOrderUseCase(
        repository=repository,
        notification_service=notification_service,
    )

    order = create_order_use_case.execute(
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

    print(f"Orden creada: {order.id}")
    print(f"Total: {order.total}")
    print(f"Estatus inicial: {order.status}")

    paid_order = pay_order_use_case.execute(order.id)

    print(f"Estatus final: {paid_order.status}")


if __name__ == "__main__":
    main()
