"""Generate deterministic, synthetic retail data for the Power BI dashboard."""

from __future__ import annotations

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path
from typing import Iterable

PRODUCTS = (
    ("P-001", "Everyday Mug", "Home", "12.99", "5.10"),
    ("P-002", "Desk Lamp", "Home", "34.90", "16.20"),
    ("P-003", "Grid Notebook", "Stationery", "8.50", "2.75"),
    ("P-004", "Gel Pen Set", "Stationery", "6.25", "1.80"),
    ("P-005", "Canvas Tote", "Accessories", "18.00", "7.20"),
    ("P-006", "Travel Bottle", "Accessories", "22.50", "9.40"),
    ("P-007", "Wireless Mouse", "Electronics", "29.99", "14.00"),
    ("P-008", "USB-C Hub", "Electronics", "44.00", "23.50"),
    ("P-009", "Plant Pot", "Home", "15.75", "6.10"),
    ("P-010", "Weekly Planner", "Stationery", "11.20", "3.90"),
)
REGIONS = ("North", "South", "East", "West")
CHANNELS = ("Online", "Retail", "Partner")
SEGMENTS = ("Consumer", "Small Business", "Enterprise")
START_DATE = date(2024, 1, 1)
DATE_RANGE_DAYS = 731


def _write_csv(path: Path, headers: list[str], rows: Iterable[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def generate(
    output_dir: Path,
    seed: int = 2025,
    order_count: int = 600,
) -> dict[str, Path]:
    if order_count < 1:
        raise ValueError("order_count must be at least 1")

    rng = random.Random(seed)
    output_dir.mkdir(parents=True, exist_ok=True)

    product_rows = [
        {
            "ProductID": product_id,
            "ProductName": product_name,
            "Category": category,
            "UnitPrice": unit_price,
            "UnitCost": unit_cost,
        }
        for product_id, product_name, category, unit_price, unit_cost in PRODUCTS
    ]
    customer_rows = [
        {
            "CustomerID": f"C-{customer_number:04d}",
            "Segment": rng.choice(SEGMENTS),
            "SignupDate": (START_DATE - timedelta(days=rng.randint(0, 900))).isoformat(),
        }
        for customer_number in range(1, 151)
    ]

    sales_rows: list[dict[str, object]] = []
    product_ids = [product[0] for product in PRODUCTS]
    for order_number in range(1, order_count + 1):
        order_id = f"O-{order_number:05d}"
        order_date = START_DATE + timedelta(days=rng.randrange(DATE_RANGE_DAYS))
        customer_id = f"C-{rng.randint(1, 150):04d}"
        line_count = rng.randint(1, 3)
        for line_number, product_id in enumerate(rng.sample(product_ids, line_count), start=1):
            sales_rows.append(
                {
                    "OrderLineID": f"{order_id}-{line_number:02d}",
                    "OrderID": order_id,
                    "OrderDate": order_date.isoformat(),
                    "CustomerID": customer_id,
                    "ProductID": product_id,
                    "Region": rng.choice(REGIONS),
                    "Channel": rng.choice(CHANNELS),
                    "Quantity": rng.randint(1, 5),
                    "DiscountPct": rng.choice(("0.00", "0.05", "0.10", "0.15")),
                }
            )

    paths = {
        "sales": output_dir / "sales.csv",
        "products": output_dir / "products.csv",
        "customers": output_dir / "customers.csv",
    }
    _write_csv(
        paths["sales"],
        [
            "OrderLineID",
            "OrderID",
            "OrderDate",
            "CustomerID",
            "ProductID",
            "Region",
            "Channel",
            "Quantity",
            "DiscountPct",
        ],
        sales_rows,
    )
    _write_csv(
        paths["products"],
        ["ProductID", "ProductName", "Category", "UnitPrice", "UnitCost"],
        product_rows,
    )
    _write_csv(paths["customers"], ["CustomerID", "Segment", "SignupDate"], customer_rows)
    return paths


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("data/generated"),
        help="Output directory (default: data/generated)",
    )
    parser.add_argument("--seed", type=int, default=2025, help="Random seed")
    parser.add_argument("--orders", type=int, default=600, help="Number of synthetic orders")
    args = parser.parse_args()
    paths = generate(args.output_dir, seed=args.seed, order_count=args.orders)
    for name, path in paths.items():
        print(f"Wrote {name}: {path}")


if __name__ == "__main__":
    main()
