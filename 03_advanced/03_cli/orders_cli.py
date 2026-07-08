import argparse
import json
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
ORDERS_FILE = BASE_DIR / "orders.json"


def load_orders(file_path: Path = ORDERS_FILE) -> list[dict[str, Any]]:
    if not file_path.exists():
        return []

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("El archivo de órdenes debe contener una lista")

    return data


def save_orders(
    orders: list[dict[str, Any]],
    file_path: Path = ORDERS_FILE,
) -> None:
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(orders, file, indent=2, ensure_ascii=False)


def create_order(
    customer: str,
    total: float,
    file_path: Path = ORDERS_FILE,
) -> dict[str, Any]:
    if total <= 0:
        raise ValueError("El total debe ser mayor a cero")

    orders = load_orders(file_path)
    next_id = len(orders) + 1

    order = {
        "id": next_id,
        "customer": customer,
        "total": total,
        "status": "created",
    }

    orders.append(order)
    save_orders(orders, file_path)

    return order


def list_orders(file_path: Path = ORDERS_FILE) -> list[dict[str, Any]]:
    return load_orders(file_path)


def get_order(
    order_id: int,
    file_path: Path = ORDERS_FILE,
) -> dict[str, Any] | None:
    orders = load_orders(file_path)

    for order in orders:
        if order["id"] == order_id:
            return order

    return None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI para administrar órdenes de entrenamiento"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    create_parser = subparsers.add_parser("create", help="Crear una orden")
    create_parser.add_argument("--customer", required=True, help="Nombre del cliente")
    create_parser.add_argument("--total", required=True, type=float, help="Total")

    subparsers.add_parser("list", help="Listar órdenes")

    get_parser = subparsers.add_parser("get", help="Consultar una orden")
    get_parser.add_argument("--id", required=True, type=int, help="ID de la orden")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "create":
            order = create_order(
                customer=args.customer,
                total=args.total,
            )
            print(f"Orden creada: {order}")

        elif args.command == "list":
            orders = list_orders()
            print(json.dumps(orders, indent=2, ensure_ascii=False))

        elif args.command == "get":
            found_order = get_order(args.id)

            if found_order is None:
                print("Orden no encontrada")
                return

        print(json.dumps(found_order, indent=2, ensure_ascii=False))

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
