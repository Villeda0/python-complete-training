from fastapi_auth import hash_password
from fastapi_models import Order, OrderItem, User
from fastapi_schemas import OrderCreate, UserCreate
from sqlalchemy.orm import Session, selectinload


def create_user(db: Session, user_data: UserCreate) -> User:
    user = User(
        username=user_data.username,
        hashed_password=hash_password(user_data.password),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_user_by_username(db: Session, username: str) -> User | None:
    return db.query(User).filter(User.username == username).first()


def create_order(db: Session, order_data: OrderCreate, user_id: int) -> Order:
    total = sum(item.quantity * item.unit_price for item in order_data.items)

    order = Order(
        status=order_data.status,
        total=total,
        user_id=user_id,
    )

    for item_data in order_data.items:
        order.items.append(
            OrderItem(
                product_name=item_data.product_name,
                quantity=item_data.quantity,
                unit_price=item_data.unit_price,
            )
        )

    db.add(order)
    db.commit()
    db.refresh(order)

    return order


def get_order_by_id(db: Session, order_id: int, user_id: int) -> Order | None:
    return (
        db.query(Order)
        .options(selectinload(Order.items))
        .filter(Order.id == order_id, Order.user_id == user_id)
        .first()
    )


def get_orders(db: Session, user_id: int) -> list[Order]:
    return list(
        db.query(Order)
        .options(selectinload(Order.items))
        .filter(Order.user_id == user_id)
        .all()
    )


def update_order_status(
    db: Session,
    order_id: int,
    status: str,
    user_id: int,
) -> Order | None:
    order = get_order_by_id(db, order_id, user_id)

    if order is None:
        return None

    order.status = status
    db.commit()
    db.refresh(order)

    return order


def delete_order(db: Session, order_id: int, user_id: int) -> bool:
    order = get_order_by_id(db, order_id, user_id)

    if order is None:
        return False

    db.delete(order)
    db.commit()

    return True
