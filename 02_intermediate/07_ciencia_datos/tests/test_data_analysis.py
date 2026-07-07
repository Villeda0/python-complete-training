import sys
from pathlib import Path

import pandas as pd
import pytest

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from data_analysis import (  # noqa: E402
    add_total_column,
    calculate_revenue_by_category,
    calculate_total_revenue,
    filter_paid_sales,
    get_top_customers,
    load_sales_data,
)


def test_load_sales_data(tmp_path: Path) -> None:
    file_path = tmp_path / "sales.csv"
    file_path.write_text(
        "order_id,customer,category,quantity,unit_price,status\n"
        "1,Rodrigo,technology,1,12000,paid\n",
        encoding="utf-8",
    )

    dataframe = load_sales_data(file_path)

    assert len(dataframe) == 1
    assert dataframe.iloc[0]["customer"] == "Rodrigo"


def test_load_sales_data_missing_columns(tmp_path: Path) -> None:
    file_path = tmp_path / "sales.csv"
    file_path.write_text(
        "order_id,customer\n1,Rodrigo\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Columnas faltantes"):
        load_sales_data(file_path)


def test_add_total_column() -> None:
    dataframe = pd.DataFrame(
        {
            "quantity": [1, 2],
            "unit_price": [100, 250],
        }
    )

    result = add_total_column(dataframe)

    assert list(result["total"]) == [100, 500]


def test_filter_paid_sales() -> None:
    dataframe = pd.DataFrame(
        {
            "status": ["paid", "pending", "paid"],
        }
    )

    result = filter_paid_sales(dataframe)

    assert len(result) == 2


def test_calculate_total_revenue() -> None:
    dataframe = pd.DataFrame(
        {
            "status": ["paid", "pending", "paid"],
            "total": [100, 200, 300],
        }
    )

    result = calculate_total_revenue(dataframe)

    assert result == 400.0


def test_calculate_revenue_by_category() -> None:
    dataframe = pd.DataFrame(
        {
            "category": ["technology", "office", "technology"],
            "status": ["paid", "paid", "pending"],
            "total": [12000, 500, 800],
        }
    )

    result = calculate_revenue_by_category(dataframe)

    assert result.iloc[0]["category"] == "technology"
    assert result.iloc[0]["total"] == 12000


def test_get_top_customers() -> None:
    dataframe = pd.DataFrame(
        {
            "customer": ["Rodrigo", "Ana", "Sofia"],
            "status": ["paid", "paid", "paid"],
            "total": [12000, 500, 15000],
        }
    )

    result = get_top_customers(dataframe, limit=2)

    assert len(result) == 2
    assert result.iloc[0]["customer"] == "Sofia"
