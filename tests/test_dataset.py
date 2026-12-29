import csv
from datetime import date
from pathlib import Path

import pytest

from src.generate_data import generate


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def test_generated_dataset_is_reproducible(tmp_path: Path) -> None:
    first = generate(tmp_path / "first", seed=17, order_count=25)
    second = generate(tmp_path / "second", seed=17, order_count=25)

    for name in first:
        assert first[name].read_bytes() == second[name].read_bytes()


def test_generated_facts_have_valid_dimension_keys_and_ranges(tmp_path: Path) -> None:
    paths = generate(tmp_path, seed=2025, order_count=600)
    sales = _read_csv(paths["sales"])
    products = _read_csv(paths["products"])
    customers = _read_csv(paths["customers"])
    product_ids = {row["ProductID"] for row in products}
    customer_ids = {row["CustomerID"] for row in customers}
    line_ids = [row["OrderLineID"] for row in sales]

    assert len(line_ids) == len(set(line_ids))
    assert all(row["ProductID"] in product_ids for row in sales)
    assert all(row["CustomerID"] in customer_ids for row in sales)
    assert all(int(row["Quantity"]) > 0 for row in sales)
    assert all(0 <= float(row["DiscountPct"]) <= 0.15 for row in sales)
    assert {date.fromisoformat(row["OrderDate"]).year for row in sales} == {2024, 2025}


def test_generator_rejects_empty_order_count(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="at least 1"):
        generate(tmp_path, order_count=0)
