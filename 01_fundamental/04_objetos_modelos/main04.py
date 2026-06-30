from dataclasses import dataclass, field
from decimal import Decimal

from pydantic import BaseModel, Field


@dataclass(order=True)
class Order:
    sort_index: Decimal = field(init=False, repr=False)
    id: int
    customer: str
    items: list[Decimal]

    def __post_init__(self) -> None:
        self.sort_index = self.total

    @property
    def total(self) -> Decimal:
        return sum(self.items, Decimal("0.00"))

    @property
    def item_count(self) -> int:
        return len(self.items)


class OrderIn(BaseModel):
    customer: str = Field(min_length=1)
    items: list[Decimal] = Field(min_length=1)


class OrderOut(BaseModel):
    id: int
    customer: str
    total: Decimal
    item_count: int


def create_order(order_id: int, order_in: OrderIn) -> Order:
    return Order(
        id=order_id,
        customer=order_in.customer,
        items=order_in.items,
    )


def to_order_out(order: Order) -> OrderOut:
    return OrderOut(
        id=order.id,
        customer=order.customer,
        total=order.total,
        item_count=order.item_count,
    )


def main() -> None:
    order_input = OrderIn(
        customer="Rodrigo",
        items=[
            Decimal("100.50"),
            Decimal("250.00"),
            Decimal("89.90"),
        ],
    )

    order = create_order(1, order_input)
    response = to_order_out(order)

    print("Entidad Order:")
    print(order)

    print("\nRespuesta OrderOut:")
    print(response.model_dump())


if __name__ == "__main__":
    main()
