import csv
import json
import logging
from collections import Counter
from decimal import Decimal
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "orders.csv"
OUTPUT_PATH = BASE_DIR / "metrics.json"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


def read_orders(csv_path: Path) -> list[dict[str, Any]]:
    orders: list[dict[str, Any]] = []

    try:
        with csv_path.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                orders.append(
                    {
                        "id": int(row["id"]),
                        "customer": row["customer"],
                        "status": row["status"],
                        "total": Decimal(row["total"]),
                        "created_at": row["created_at"],
                    }
                )

        logging.info("Archivo CSV leído correctamente: %s", csv_path)
        return orders

    except FileNotFoundError:
        logging.error("No se encontró el archivo CSV: %s", csv_path)
        return []

    except KeyError as error:
        logging.error("Falta una columna requerida en el CSV: %s", error)
        return []

    except ValueError as error:
        logging.error("Error al convertir un valor del CSV: %s", error)
        return []


def calculate_metrics(orders: list[dict[str, Any]]) -> dict[str, Any]:
    status_counter = Counter(order["status"] for order in orders)
    paid_orders = [order for order in orders if order["status"] == "paid"]
    paid_total = sum((order["total"] for order in paid_orders), Decimal("0.00"))

    return {
        "total_orders": len(orders),
        "orders_by_status": dict(status_counter),
        "paid_orders": len(paid_orders),
        "paid_total": float(paid_total),
    }


def export_metrics(metrics: dict[str, Any], output_path: Path) -> None:
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=2, ensure_ascii=False)

    logging.info("Métricas exportadas correctamente: %s", output_path)


def main() -> None:
    logging.info("Iniciando laboratorio 06")

    orders = read_orders(CSV_PATH)

    if not orders:
        logging.warning("No hay órdenes para procesar.")
        return

    metrics = calculate_metrics(orders)
    export_metrics(metrics, OUTPUT_PATH)

    print("Métricas generadas:")
    print(json.dumps(metrics, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
