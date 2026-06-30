import json
from pathlib import Path
from typing import Any


def load_orders(file_path: str) -> list[dict[str, Any]]:
    path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("El archivo JSON debe contener una lista de órdenes.")

        return data

    except FileNotFoundError:
        print(f"Error: no existe el archivo {file_path}")
        return []

    except json.JSONDecodeError:
        print("Error: el archivo no tiene un formato JSON válido.")
        return []

    except ValueError as error:
        print(f"Error de validación: {error}")
        return []


def filter_orders_by_status(
    orders: list[dict[str, Any]],
    status: str,
) -> list[dict[str, Any]]:
    return [order for order in orders if order.get("status") == status]


def calculate_total(orders: list[dict[str, Any]]) -> float:
    return sum(float(order.get("total", 0)) for order in orders)


def main() -> None:
    orders = load_orders("01_fundamental/02_fundamentos_lenguaje/orders.json")

    paid_orders = filter_orders_by_status(orders, "paid")
    pending_orders = filter_orders_by_status(orders, "pending")
    cancelled_orders = filter_orders_by_status(orders, "cancelled")

    paid_total = calculate_total(paid_orders)

    print("Resumen de órdenes")
    print("------------------")
    print(f"Total de órdenes: {len(orders)}")
    print(f"Órdenes pagadas: {len(paid_orders)}")
    print(f"Órdenes pendientes: {len(pending_orders)}")
    print(f"Órdenes canceladas: {len(cancelled_orders)}")
    print(f"Total vendido: ${paid_total:.2f}")


if __name__ == "__main__":
    main()
