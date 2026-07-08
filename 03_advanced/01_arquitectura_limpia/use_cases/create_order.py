from decimal import Decimal
from typing import TypedDict

from entities.order import Order, OrderItem
from interfaces.notification_service import NotificationService
from interfaces.order_repository import OrderRepository


class OrderItemInput(TypedDict):
    product_name: str
    quantity: int
    unit_price: str


class CreateOrderUseCase:
    def __init__(
        self,
        repository: OrderRepository,
        notification_service: NotificationService,
    ) -> None:
        self.repository = repository
        self.notification_service = notification_service

    def execute(
        self,
        order_id: int,
        customer_email: str,
        items_data: list[OrderItemInput],
    ) -> Order:
        order = Order(
            id=order_id,
            customer_email=customer_email,
            items=[
                OrderItem(
                    product_name=item["product_name"],
                    quantity=item["quantity"],
                    unit_price=Decimal(item["unit_price"]),
                )
                for item in items_data
            ],
        )

        _ = order.total

        self.repository.save(order)
        self.notification_service.send(
            customer_email,
            f"Orden creada correctamente. Total: {order.total}",
        )

        return order
