import re
from pathlib import Path

import pandas as pd


EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validate_customers(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    valid = frame.copy()
    valid["valid"] = (
        valid["customer_id"].notna()
        & valid["email"].astype("string").str.match(EMAIL_PATTERN)
    )
    invalid = valid.loc[~valid["valid"]].drop(columns="valid")
    accepted = valid.loc[valid["valid"]].drop(columns="valid")
    return accepted, invalid, quality_metrics(frame, accepted, invalid)


def validate_orders(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    valid = frame.copy()
    valid["valid"] = (
        valid["order_id"].notna()
        & valid["customer_id"].notna()
        & pd.to_numeric(valid["total_amount"], errors="coerce").fillna(-1).gt(0)
    )
    invalid = valid.loc[~valid["valid"]].drop(columns="valid")
    accepted = valid.loc[valid["valid"]].drop(columns="valid")
    return accepted, invalid, quality_metrics(frame, accepted, invalid)


def quality_metrics(frame: pd.DataFrame, accepted: pd.DataFrame, invalid: pd.DataFrame) -> dict:
    total = len(frame)
    valid_count = len(accepted)
    duplicates = int(frame.duplicated().sum())
    nulls = int(frame.isna().sum().sum())
    score = (valid_count / total * 100) if total else 100.0
    return {
        "total_records": total,
        "valid_records": valid_count,
        "invalid_records": len(invalid),
        "duplicate_records": duplicates,
        "null_records": nulls,
        "quality_score": round(score, 3),
        "validation_status": "PASSED" if score >= 95 else "FAILED",
    }


def quarantine(frame: pd.DataFrame, dataset_name: str, directory: str = "data/quarantine") -> str:
    if frame.empty:
        return ""
    target = Path(directory)
    target.mkdir(parents=True, exist_ok=True)
    path = target / f"{dataset_name}_quarantine.csv"
    frame.to_csv(path, index=False)
    return str(path)
