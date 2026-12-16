from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd


OUTPUT = Path("data/generated")


def generate_sources(rows: int = 1500) -> dict[str, int]:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(42)
    now = datetime(2026, 12, 16, 12, 0, 0)

    customers = pd.DataFrame({
        "customer_id": np.arange(1, rows + 1),
        "first_name": [f"Customer{i}" for i in range(1, rows + 1)],
        "last_name": [f"Family{i % 100}" for i in range(1, rows + 1)],
        "email": [f"customer{i}@example.com" if i % 50 else "invalid-email" for i in range(1, rows + 1)],
        "phone": [f"+1-555-{i:04d}" for i in range(1, rows + 1)],
        "city": rng.choice(["Seattle", "Austin", "Chicago", "Boston", "Denver", "Phoenix"], rows),
        "state": rng.choice(["WA", "TX", "IL", "MA", "CO", "AZ"], rows),
        "country": "USA",
        "registration_date": (now - pd.to_timedelta(rng.integers(30, 1800, rows), unit="D")).date,
        "updated_at": pd.to_datetime(now - pd.to_timedelta(rng.integers(0, 45, rows), unit="D")),
    })
    customers = pd.concat([customers, customers.iloc[[2, 20, 100]].copy()], ignore_index=True)
    customers.loc[customers.index[:3], "city"] = None

    order_count = rows * 2
    order_dates = pd.to_datetime(now - pd.to_timedelta(rng.integers(0, 365, order_count), unit="D"))
    orders = pd.DataFrame({
        "order_id": np.arange(10001, 10001 + order_count),
        "customer_id": rng.integers(1, rows + 1, order_count),
        "order_date": order_dates,
        "order_status": rng.choice(["NEW", "PROCESSING", "SHIPPED", "DELIVERED", "CANCELLED"], order_count),
        "total_amount": np.round(rng.uniform(12, 2500, order_count), 2),
        "payment_status": rng.choice(["PENDING", "PAID", "FAILED", "REFUNDED"], order_count),
        "updated_at": order_dates + pd.to_timedelta(rng.integers(0, 5, order_count), unit="D"),
    })
    orders.loc[orders.index[:2], "total_amount"] = [-10.0, 0.0]
    orders = pd.concat([orders, orders.iloc[[5, 50]].copy()], ignore_index=True)

    product_count = max(rows // 5, 300)
    products = pd.DataFrame({
        "product_id": np.arange(5001, 5001 + product_count),
        "product_name": [f"Enterprise Product {i}" for i in range(1, product_count + 1)],
        "category": rng.choice(["Electronics", "Home", "Apparel", "Sports", "Grocery"], product_count),
        "subcategory": rng.choice(["Premium", "Standard", "Economy"], product_count),
        "brand": rng.choice(["Northstar", "Vertex", "Atlas", "Summit"], product_count),
        "unit_price": np.round(rng.uniform(8, 900, product_count), 2),
        "cost_price": np.round(rng.uniform(4, 700, product_count), 2),
        "stock_quantity": rng.integers(-5, 500, product_count),
        "updated_at": pd.to_datetime(now - pd.to_timedelta(rng.integers(0, 60, product_count), unit="D")),
    })
    products.loc[products.index[:2], "cost_price"] = [-1.0, np.nan]

    payments = pd.DataFrame({
        "payment_id": np.arange(90001, 90001 + order_count),
        "order_id": np.arange(10001, 10001 + order_count),
        "payment_method": rng.choice(["CARD", "BANK", "PAYPAL", "APPLE_PAY"], order_count),
        "payment_amount": np.round(rng.uniform(12, 2500, order_count), 2),
        "payment_status": rng.choice(["AUTHORIZED", "CAPTURED", "FAILED", "REFUNDED"], order_count),
        "transaction_date": pd.to_datetime(order_dates),
        "updated_at": pd.to_datetime(order_dates + pd.to_timedelta(rng.integers(0, 4, order_count), unit="D")),
    })

    warehouses = [1, 2, 3, 4]
    inventory_rows = product_count * len(warehouses)
    inventory = pd.DataFrame({
        "inventory_id": np.arange(70001, 70001 + inventory_rows),
        "product_id": np.tile(np.arange(5001, 5001 + product_count), len(warehouses)),
        "warehouse_id": np.repeat(warehouses, product_count),
        "available_quantity": rng.integers(-10, 600, inventory_rows),
        "reserved_quantity": rng.integers(0, 100, inventory_rows),
        "snapshot_date": (now - pd.to_timedelta(rng.integers(0, 7, inventory_rows), unit="D")).date,
    })

    api_rows = pd.DataFrame({
        "api_record_id": np.arange(1, 501),
        "record_type": rng.choice(["PROMOTION", "CATALOG_EVENT", "MARKET_FEED"], 500),
        "value": np.round(rng.uniform(1, 100, 500), 2),
        "event_timestamp": pd.to_datetime(now - pd.to_timedelta(rng.integers(0, 30, 500), unit="D")),
    })

    frames = {
        "customers": customers,
        "orders": orders,
        "products": products,
        "payments": payments,
        "inventory": inventory,
        "api_data": api_rows,
    }
    for name, frame in frames.items():
        frame.to_csv(OUTPUT / f"{name}.csv", index=False)
        frame.to_json(OUTPUT / f"{name}.json", orient="records", date_format="iso", indent=2)
        frame.to_parquet(OUTPUT / f"{name}.parquet", index=False)
    return {name: len(frame) for name, frame in frames.items()}


if __name__ == "__main__":
    print(generate_sources())
