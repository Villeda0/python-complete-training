import json
import sys
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from orders_cli import (  # noqa: E402
    build_parser,
    create_order,
    get_order,
    list_orders,
    load_orders,
    save_orders,
)


def test_load_orders_when_file_does_not_exist(tmp_path: Path) -> None:
    file_path = tmp_path / "orders.json"

    orders = load_orders(file_path)

    assert orders == []


def test_save_and_load_orders(tmp_path: Path) -> None:
    file_path = tmp_path / "orders.json"
    orders = [
        {
            "id": 1,
            "customer": "Rodrigo",
            "total": 1200.0,
            "status": "created",
        }
    ]

    save_orders(orders, file_path)
    loaded_orders = load_orders(file_path)

    assert loaded_orders == orders


def test_load_orders_with_invalid_format(tmp_path: Path) -> None:
    file_path = tmp_path / "orders.json"
    file_path.write_text(
        json.dumps({"id": 1}),
        encoding="utf-8",
    )

    with pytest.raises(
        ValueError, match="El archivo de órdenes debe contener una lista"
    ):
        load_orders(file_path)


def test_create_order(tmp_path: Path) -> None:
    file_path = tmp_path / "orders.json"

    order = create_order(
        customer="Rodrigo",
        total=1200.0,
        file_path=file_path,
    )

    assert order["id"] == 1
    assert order["customer"] == "Rodrigo"
    assert order["total"] == 1200.0
    assert order["status"] == "created"


def test_create_order_with_invalid_total(tmp_path: Path) -> None:
    file_path = tmp_path / "orders.json"

    with pytest.raises(ValueError, match="El total debe ser mayor a cero"):
        create_order(
            customer="Rodrigo",
            total=0,
            file_path=file_path,
        )


def test_list_orders(tmp_path: Path) -> None:
    file_path = tmp_path / "orders.json"

    create_order("Rodrigo", 1200.0, file_path)
    create_order("Ana", 800.0, file_path)

    orders = list_orders(file_path)

    assert len(orders) == 2


def test_get_order(tmp_path: Path) -> None:
    file_path = tmp_path / "orders.json"

    create_order("Rodrigo", 1200.0, file_path)

    order = get_order(1, file_path)

    assert order is not None
    assert order["customer"] == "Rodrigo"


def test_get_order_not_found(tmp_path: Path) -> None:
    file_path = tmp_path / "orders.json"

    create_order("Rodrigo", 1200.0, file_path)

    order = get_order(999, file_path)

    assert order is None


def test_build_parser_create_command() -> None:
    parser = build_parser()

    args = parser.parse_args(
        [
            "create",
            "--customer",
            "Rodrigo",
            "--total",
            "1200",
        ]
    )

    assert args.command == "create"
    assert args.customer == "Rodrigo"
    assert args.total == 1200.0
