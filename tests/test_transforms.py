import pandas as pd

from src.quality.validate import validate_customers, validate_orders
from src.transform.transforms import clean_text, coerce_numeric, deduplicate, standardize_timestamps


def test_clean_text_strips_values():
    frame = pd.DataFrame({"name": ["  Alice ", "Bob  "]})
    result = clean_text(frame)
    assert result["name"].tolist() == ["Alice", "Bob"]


def test_deduplicate_keeps_latest_record():
    frame = pd.DataFrame({
        "customer_id": [1, 1, 2],
        "updated_at": ["2026-01-01", "2026-02-01", "2026-01-01"],
    })
    result = deduplicate(frame, "customer_id", "updated_at")
    assert len(result) == 2
    assert result.loc[result["customer_id"].eq(1), "updated_at"].iloc[0] == "2026-02-01"


def test_numeric_coercion():
    frame = pd.DataFrame({"amount": ["10.50", "bad", None]})
    result = coerce_numeric(frame, ["amount"])
    assert pd.isna(result.loc[2, "amount"])
    assert result.loc[0, "amount"] == 10.5


def test_customer_validation_quarantines_invalid_email():
    frame = pd.DataFrame({
        "customer_id": [1, 2],
        "email": ["valid@example.com", "invalid"],
    })
    accepted, invalid, metrics = validate_customers(frame)
    assert len(accepted) == 1
    assert len(invalid) == 1
    assert metrics["validation_status"] == "FAILED"


def test_order_validation_rejects_negative_total():
    frame = pd.DataFrame({
        "order_id": [1, 2],
        "customer_id": [10, 11],
        "total_amount": [25.0, -5.0],
    })
    accepted, invalid, metrics = validate_orders(frame)
    assert len(accepted) == 1
    assert len(invalid) == 1
    assert metrics["invalid_records"] == 1


def test_timestamp_standardization():
    frame = pd.DataFrame({"updated_at": ["2026-01-01", "not-a-date"]})
    result = standardize_timestamps(frame, ["updated_at"])
    assert pd.isna(result.loc[1, "updated_at"])
