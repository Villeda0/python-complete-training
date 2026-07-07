from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Payment:
    amount: Decimal
    method: str
    reference: str


class PaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount: Decimal) -> Payment:
        pass


class CardPaymentProcessor(PaymentProcessor):
    def process(self, amount: Decimal) -> Payment:
        return Payment(
            amount=amount,
            method="card",
            reference="CARD-APPROVED",
        )


class CashPaymentProcessor(PaymentProcessor):
    def process(self, amount: Decimal) -> Payment:
        return Payment(
            amount=amount,
            method="cash",
            reference="CASH-RECEIVED",
        )


class TransferPaymentProcessor(PaymentProcessor):
    def process(self, amount: Decimal) -> Payment:
        return Payment(
            amount=amount,
            method="transfer",
            reference="TRANSFER-CONFIRMED",
        )


class PaymentProcessorFactory:
    @staticmethod
    def create(method: str) -> PaymentProcessor:
        processors: dict[str, PaymentProcessor] = {
            "card": CardPaymentProcessor(),
            "cash": CashPaymentProcessor(),
            "transfer": TransferPaymentProcessor(),
        }

        processor = processors.get(method)

        if processor is None:
            raise ValueError(f"Método de pago no soportado: {method}")

        return processor


class ShippingStrategy(ABC):
    @abstractmethod
    def calculate_cost(self, subtotal: Decimal) -> Decimal:
        pass


class StandardShipping(ShippingStrategy):
    def calculate_cost(self, subtotal: Decimal) -> Decimal:
        if subtotal >= Decimal("1000"):
            return Decimal("0.00")

        return Decimal("99.00")


class ExpressShipping(ShippingStrategy):
    def calculate_cost(self, subtotal: Decimal) -> Decimal:
        return subtotal * Decimal("0.10")


class PickupShipping(ShippingStrategy):
    def calculate_cost(self, subtotal: Decimal) -> Decimal:
        return Decimal("0.00")


@dataclass
class Order:
    id: int
    customer: str
    subtotal: Decimal
    shipping_cost: Decimal
    payment: Payment

    @property
    def total(self) -> Decimal:
        return self.subtotal + self.shipping_cost


class OrderRepository(ABC):
    @abstractmethod
    def save(self, order: Order) -> None:
        pass

    @abstractmethod
    def get_by_id(self, order_id: int) -> Order | None:
        pass


class InMemoryOrderRepository(OrderRepository):
    def __init__(self) -> None:
        self.orders: dict[int, Order] = {}

    def save(self, order: Order) -> None:
        self.orders[order.id] = order

    def get_by_id(self, order_id: int) -> Order | None:
        return self.orders.get(order_id)


class CheckoutService:
    def __init__(
        self,
        repository: OrderRepository,
        shipping_strategy: ShippingStrategy,
    ) -> None:
        self.repository = repository
        self.shipping_strategy = shipping_strategy

    def checkout(
        self,
        order_id: int,
        customer: str,
        subtotal: Decimal,
        payment_method: str,
    ) -> Order:
        if subtotal <= Decimal("0"):
            raise ValueError("El subtotal debe ser mayor a cero")

        shipping_cost = self.shipping_strategy.calculate_cost(subtotal)
        payment_processor = PaymentProcessorFactory.create(payment_method)
        payment = payment_processor.process(subtotal + shipping_cost)

        order = Order(
            id=order_id,
            customer=customer,
            subtotal=subtotal,
            shipping_cost=shipping_cost,
            payment=payment,
        )

        self.repository.save(order)

        return order
