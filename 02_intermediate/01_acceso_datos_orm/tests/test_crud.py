import sys
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from crud import (  # noqa: E402
    create_order,
    create_user,
    delete_order,
    get_order_by_id,
    update_order_status,
)
from database import Base  # noqa: E402
from schemas import OrderCreate, OrderItemCreate, UserCreate  # noqa: E402


def create_test_session() -> Session:
    engine = create_engine("sqlite:///:memory:")
    testing_session_local = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
    )

    Base.metadata.create_all(bind=engine)

    return testing_session_local()


def test_create_user() -> None:
    db = create_test_session()

    try:
        user = create_user(
            db,
            UserCreate(
                name="Rodrigo",
                email="rodrigo@example.com",
            ),
        )

        assert user.id is not None
        assert user.name == "Rodrigo"
        assert user.email == "rodrigo@example.com"

    finally:
        db.close()


def test_create_order_with_items() -> None:
    db = create_test_session()

    try:
        user = create_user(
            db,
            UserCreate(
                name="Rodrigo",
                email="rodrigo@example.com",
            ),
        )

        order = create_order(
            db,
            OrderCreate(
                user_id=user.id,
                status="paid",
                items=[
                    OrderItemCreate(
                        product_name="Laptop",
                        quantity=1,
                        unit_price=12000.00,
                    ),
                    OrderItemCreate(
                        product_name="Mouse",
                        quantity=2,
                        unit_price=250.00,
                    ),
                ],
            ),
        )

        assert order.id is not None
        assert order.status == "paid"
        assert float(order.total) == 12500.00
        assert len(order.items) == 2

    finally:
        db.close()


def test_update_order_status() -> None:
    db = create_test_session()

    try:
        user = create_user(
            db,
            UserCreate(
                name="Rodrigo",
                email="rodrigo@example.com",
            ),
        )

        order = create_order(
            db,
            OrderCreate(
                user_id=user.id,
                status="paid",
                items=[
                    OrderItemCreate(
                        product_name="Laptop",
                        quantity=1,
                        unit_price=12000.00,
                    )
                ],
            ),
        )

        updated_order = update_order_status(db, order.id, "delivered")

        assert updated_order is not None
        assert updated_order.status == "delivered"

    finally:
        db.close()


def test_delete_order() -> None:
    db = create_test_session()

    try:
        user = create_user(
            db,
            UserCreate(
                name="Rodrigo",
                email="rodrigo@example.com",
            ),
        )

        order = create_order(
            db,
            OrderCreate(
                user_id=user.id,
                status="paid",
                items=[
                    OrderItemCreate(
                        product_name="Laptop",
                        quantity=1,
                        unit_price=12000.00,
                    )
                ],
            ),
        )

        deleted = delete_order(db, order.id)
        found_order = get_order_by_id(db, order.id)

        assert deleted is True
        assert found_order is None

    finally:
        db.close()
