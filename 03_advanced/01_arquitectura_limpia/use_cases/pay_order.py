from entities.order import Order
from interfaces.notification_service import NotificationService
from interfaces.order_repository import OrderRepository


class PayOrderUseCase:
    def __init__(
        self,
        repository: OrderRepository,
        notification_service: NotificationService,
    ) -> None:
        self.repository = repository
        self.notification_service = notification_service

    def execute(self, order_id: int) -> Order:
        order = self.repository.get_by_id(order_id)

        if order is None:
            raise ValueError("Orden no encontrada")

        order.mark_as_paid()
        self.repository.save(order)
        self.notification_service.send(
            order.customer_email,
            f"Orden {order.id} pagada correctamente.",
        )

        return order
