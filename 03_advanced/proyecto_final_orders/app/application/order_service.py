from decimal import Decimal

from app.api.schemas import OrderCreate, UserCreate
from app.infrastructure.models import OrderItemModel, OrderModel, UserModel
from app.security.auth import hash_password
from sqlalchemy.orm import Session, selectinload


def create_user(db: Session, user_data: UserCreate) -> UserModel:
    user = UserModel(
        username=user_data.username,
        hashed_password=hash_password(user_data.password),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_user_by_username(db: Session, username: str) -> UserModel | None:
    return db.query(UserModel).filter(UserModel.username == username).first()


def create_order(
    db: Session,
    order_data: OrderCreate,
    user_id: int,
) -> OrderModel:
    total = sum(
        (item.quantity * item.unit_price for item in order_data.items),
        Decimal("0.00"),
    )

    order = OrderModel(
        status="created",
        total=total,
        user_id=user_id,
    )

    for item in order_data.items:
        order.items.append(
            OrderItemModel(
                product_name=item.product_name,
                quantity=item.quantity,
                unit_price=item.unit_price,
            )
        )

    db.add(order)
    db.commit()
    db.refresh(order)

    return order


def get_orders_by_user(db: Session, user_id: int) -> list[OrderModel]:
    return (
        db.query(OrderModel)
        .options(selectinload(OrderModel.items))
        .filter(OrderModel.user_id == user_id)
        .all()
    )


def get_order_by_id(
    db: Session,
    order_id: int,
    user_id: int,
) -> OrderModel | None:
    return (
        db.query(OrderModel)
        .options(selectinload(OrderModel.items))
        .filter(
            OrderModel.id == order_id,
            OrderModel.user_id == user_id,
        )
        .first()
    )


def pay_order(
    db: Session,
    order: OrderModel,
) -> OrderModel:
    if order.status != "created":
        raise ValueError("Solo una orden creada puede pagarse")

    order.status = "paid"

    db.commit()
    db.refresh(order)

    return order


def delete_order(
    db: Session,
    order: OrderModel,
) -> None:
    db.delete(order)
    db.commit()
