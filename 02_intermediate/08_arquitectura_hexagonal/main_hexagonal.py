from adapters.console_notification_service import ConsoleNotificationService
from adapters.in_memory_order_repository import InMemoryOrderRepository
from application.create_order import CreateOrderUseCase


def main() -> None:
    repository = InMemoryOrderRepository()
    notification_service = ConsoleNotificationService()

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

    print(f"Orden creada: {order.id}")
    print(f"Total: {order.total}")
    print(f"Estatus: {order.status}")


if __name__ == "__main__":
    main()
