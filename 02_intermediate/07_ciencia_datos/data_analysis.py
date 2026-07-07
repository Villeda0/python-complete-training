from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "sales.csv"


def load_sales_data(file_path: Path) -> pd.DataFrame:
    dataframe = pd.read_csv(file_path)

    required_columns = {
        "order_id",
        "customer",
        "category",
        "quantity",
        "unit_price",
        "status",
    }

    missing_columns = required_columns - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Columnas faltantes: {missing_columns}")

    return dataframe


def add_total_column(dataframe: pd.DataFrame) -> pd.DataFrame:
    result = dataframe.copy()
    result["total"] = result["quantity"] * result["unit_price"]

    return result


def filter_paid_sales(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe[dataframe["status"] == "paid"].copy()


def calculate_total_revenue(dataframe: pd.DataFrame) -> float:
    paid_sales = filter_paid_sales(dataframe)

    return float(paid_sales["total"].sum())


def calculate_revenue_by_category(dataframe: pd.DataFrame) -> pd.DataFrame:
    paid_sales = filter_paid_sales(dataframe)

    result = (
        paid_sales.groupby("category", as_index=False)["total"]
        .sum()
        .sort_values(by="total", ascending=False)
    )

    return result


def get_top_customers(dataframe: pd.DataFrame, limit: int = 3) -> pd.DataFrame:
    paid_sales = filter_paid_sales(dataframe)

    result = (
        paid_sales.groupby("customer", as_index=False)["total"]
        .sum()
        .sort_values(by="total", ascending=False)
        .head(limit)
    )

    return result


def main() -> None:
    sales = load_sales_data(DATA_PATH)
    sales_with_total = add_total_column(sales)

    total_revenue = calculate_total_revenue(sales_with_total)
    revenue_by_category = calculate_revenue_by_category(sales_with_total)
    top_customers = get_top_customers(sales_with_total)

    print(f"Total vendido: ${total_revenue:,.2f}")
    print("\nVentas por categoría:")
    print(revenue_by_category)
    print("\nTop clientes:")
    print(top_customers)


if __name__ == "__main__":
    main()
