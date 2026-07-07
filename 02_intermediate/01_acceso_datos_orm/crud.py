from models import Order, OrderItem, User
from schemas import OrderCreate, UserCreate
from sqlalchemy.orm import Session, selectinload


def create_user(db: Session, user_data: UserCreate) -> User:
    user = User(
        name=user_data.name,
        email=str(user_data.email),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_user_by_id(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)


def get_users(db: Session) -> list[User]:
    return list(db.query(User).all())


def create_order(db: Session, order_data: OrderCreate) -> Order:
    total = sum(item.quantity * item.unit_price for item in order_data.items)

    order = Order(
        user_id=order_data.user_id,
        status=order_data.status,
        total=total,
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


def get_order_by_id(db: Session, order_id: int) -> Order | None:
    return (
        db.query(Order)
        .options(selectinload(Order.items), selectinload(Order.user))
        .filter(Order.id == order_id)
        .first()
    )


def get_orders(db: Session) -> list[Order]:
    return list(
        db.query(Order)
        .options(selectinload(Order.items), selectinload(Order.user))
        .all()
    )


def update_order_status(db: Session, order_id: int, status: str) -> Order | None:
    order = get_order_by_id(db, order_id)

    if order is None:
        return None

    order.status = status
    db.commit()
    db.refresh(order)

    return order


def delete_order(db: Session, order_id: int) -> bool:
    order = get_order_by_id(db, order_id)

    if order is None:
        return False

    db.delete(order)
    db.commit()

    return True
