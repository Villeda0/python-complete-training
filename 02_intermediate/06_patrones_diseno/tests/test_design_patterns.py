import sys
from decimal import Decimal
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from design_patterns import (  # noqa: E402
    CheckoutService,
    ExpressShipping,
    InMemoryOrderRepository,
    PaymentProcessorFactory,
    PickupShipping,
    StandardShipping,
)


def test_payment_processor_factory_card() -> None:
    processor = PaymentProcessorFactory.create("card")

    payment = processor.process(Decimal("500"))

    assert payment.method == "card"
    assert payment.amount == Decimal("500")
    assert payment.reference == "CARD-APPROVED"


def test_payment_processor_factory_invalid_method() -> None:
    with pytest.raises(ValueError, match="Método de pago no soportado"):
        PaymentProcessorFactory.create("bitcoin")


def test_standard_shipping_free_when_subtotal_is_high() -> None:
    shipping = StandardShipping()

    cost = shipping.calculate_cost(Decimal("1200"))

    assert cost == Decimal("0.00")


def test_standard_shipping_has_cost_when_subtotal_is_low() -> None:
    shipping = StandardShipping()

    cost = shipping.calculate_cost(Decimal("800"))

    assert cost == Decimal("99.00")


def test_express_shipping() -> None:
    shipping = ExpressShipping()

    cost = shipping.calculate_cost(Decimal("1000"))

    assert cost == Decimal("100.00")


def test_pickup_shipping() -> None:
    shipping = PickupShipping()

    cost = shipping.calculate_cost(Decimal("1000"))

    assert cost == Decimal("0.00")


def test_checkout_service_with_standard_shipping() -> None:
    repository = InMemoryOrderRepository()
    service = CheckoutService(
        repository=repository,
        shipping_strategy=StandardShipping(),
    )

    order = service.checkout(
        order_id=1,
        customer="Rodrigo",
        subtotal=Decimal("800"),
        payment_method="card",
    )

    assert order.id == 1
    assert order.customer == "Rodrigo"
    assert order.subtotal == Decimal("800")
    assert order.shipping_cost == Decimal("99.00")
    assert order.total == Decimal("899.00")
    assert order.payment.method == "card"
    assert repository.get_by_id(1) == order


def test_checkout_service_with_invalid_subtotal() -> None:
    repository = InMemoryOrderRepository()
    service = CheckoutService(
        repository=repository,
        shipping_strategy=StandardShipping(),
    )

    with pytest.raises(ValueError, match="El subtotal debe ser mayor a cero"):
        service.checkout(
            order_id=1,
            customer="Rodrigo",
            subtotal=Decimal("0"),
            payment_method="card",
        )
