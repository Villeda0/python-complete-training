from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class OrderItem:
    product_name: str
    quantity: int
    unit_price: Decimal

    @property
    def subtotal(self) -> Decimal:
        return self.quantity * self.unit_price


@dataclass
class Order:
    customer_email: str
    items: list[OrderItem]

    @property
    def total(self) -> Decimal:
        return sum((item.subtotal for item in self.items), Decimal("0.00"))


class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, total: Decimal) -> Decimal:
        pass


class NoDiscount(DiscountStrategy):
    def apply(self, total: Decimal) -> Decimal:
        return total


class PercentageDiscount(DiscountStrategy):
    def __init__(self, percentage: Decimal) -> None:
        if percentage < Decimal("0") or percentage > Decimal("100"):
            raise ValueError("El porcentaje debe estar entre 0 y 100")

        self.percentage = percentage

    def apply(self, total: Decimal) -> Decimal:
        discount = total * (self.percentage / Decimal("100"))

        return total - discount


class OrderRepository(ABC):
    @abstractmethod
    def save(self, order: Order) -> None:
        pass


class InMemoryOrderRepository(OrderRepository):
    def __init__(self) -> None:
        self.orders: list[Order] = []

    def save(self, order: Order) -> None:
        self.orders.append(order)


class NotificationService(ABC):
    @abstractmethod
    def send(self, email: str, message: str) -> None:
        pass


class EmailNotificationService(NotificationService):
    def send(self, email: str, message: str) -> None:
        print(f"Enviando correo a {email}: {message}")


class OrderService:
    def __init__(
        self,
        repository: OrderRepository,
        notification_service: NotificationService,
        discount_strategy: DiscountStrategy,
    ) -> None:
        self.repository = repository
        self.notification_service = notification_service
        self.discount_strategy = discount_strategy

    def process_order(self, order: Order) -> Decimal:
        if not order.items:
            raise ValueError("La orden debe tener al menos un producto")

        total_with_discount = self.discount_strategy.apply(order.total)

        self.repository.save(order)
        self.notification_service.send(
            order.customer_email,
            f"Tu orden fue procesada. Total: {total_with_discount}",
        )

        return total_with_discount
