from crud import (
    create_order,
    create_user,
    delete_order,
    get_order_by_id,
    get_orders,
    get_users,
    update_order_status,
)
from database import Base, SessionLocal, engine
from schemas import OrderCreate, OrderItemCreate, UserCreate


def create_database() -> None:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def seed_data() -> None:
    db = SessionLocal()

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

        print("Usuario creado:")
        print(f"ID: {user.id}, Nombre: {user.name}, Email: {user.email}")

        print("\nOrden creada:")
        print(f"ID: {order.id}, Status: {order.status}, Total: {order.total}")

        found_order = get_order_by_id(db, order.id)

        if found_order is not None:
            print("\nOrden consultada con relación:")
            print(f"Cliente: {found_order.user.name}")
            print(f"Total: {found_order.total}")
            print("Items:")

            for item in found_order.items:
                print(
                    f"- {item.product_name} | "
                    f"Cantidad: {item.quantity} | "
                    f"Precio: {item.unit_price}"
                )

        updated_order = update_order_status(db, order.id, "delivered")

        if updated_order is not None:
            print("\nOrden actualizada:")
            print(f"ID: {updated_order.id}, Nuevo status: {updated_order.status}")

        users = get_users(db)
        orders = get_orders(db)

        print(f"\nUsuarios registrados: {len(users)}")
        print(f"Órdenes registradas: {len(orders)}")

        deleted = delete_order(db, order.id)
        print(f"\nOrden eliminada: {deleted}")

    finally:
        db.close()


def main() -> None:
    create_database()
    seed_data()


if __name__ == "__main__":
    main()
