import sys
from collections.abc import Generator
from pathlib import Path

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from fastapi_database import Base, get_db  # noqa: E402
from main_api import app  # noqa: E402

engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


def override_get_db() -> Generator[Session, None, None]:
    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()


Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)
app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_register_login_and_crud_order() -> None:
    user_response = client.post(
        "/users",
        json={
            "username": "rodrigo",
            "password": "secret123",
        },
    )

    assert user_response.status_code == 201

    login_response = client.post(
        "/login",
        data={
            "username": "rodrigo",
            "password": "secret123",
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/orders",
        json={
            "status": "paid",
            "items": [
                {
                    "product_name": "Laptop",
                    "quantity": 1,
                    "unit_price": 12000.00,
                },
                {
                    "product_name": "Mouse",
                    "quantity": 2,
                    "unit_price": 250.00,
                },
            ],
        },
        headers=headers,
    )

    assert create_response.status_code == 201

    order_data = create_response.json()
    order_id = order_data["id"]

    assert order_data["status"] == "paid"
    assert order_data["total"] == 12500.00
    assert len(order_data["items"]) == 2

    list_response = client.get("/orders", headers=headers)

    assert list_response.status_code == 200
    assert len(list_response.json()) == 1

    update_response = client.patch(
        f"/orders/{order_id}",
        json={"status": "delivered"},
        headers=headers,
    )

    assert update_response.status_code == 200
    assert update_response.json()["status"] == "delivered"

    delete_response = client.delete(f"/orders/{order_id}", headers=headers)

    assert delete_response.status_code == 204

    final_list_response = client.get("/orders", headers=headers)

    assert final_list_response.status_code == 200
    assert final_list_response.json() == []
