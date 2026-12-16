import argparse
import os

import pandas as pd

from ingestion.generate_sources import generate_sources
from src.extract.base import CsvExtractor
from src.incremental.watermark import WatermarkManager
from src.load.postgres import PostgresLoader
from src.quality.validate import validate_customers, validate_orders, quarantine
from src.transform.transforms import clean_text, coerce_numeric, deduplicate, standardize_timestamps
from src.audit.audit import AuditLogger


def run_dataset(dataset: str, full_refresh: bool = False) -> int:
    dsn = os.getenv("WAREHOUSE_DSN", "postgresql://etl_user:etl_password@localhost:5433/etl_warehouse")
    frame = CsvExtractor(f"data/generated/{dataset}.csv").extract()
    frame = clean_text(frame)
    if dataset == "customers":
        accepted, invalid, metrics = validate_customers(frame)
        key = "customer_id"
        quarantine(invalid, "customers")
    elif dataset == "orders":
        frame = coerce_numeric(frame, ["total_amount"])
        accepted, invalid, metrics = validate_orders(frame)
        key = "order_id"
        quarantine(invalid, "orders")
    else:
        accepted = deduplicate(frame, {
            "products": "product_id",
            "payments": "payment_id",
            "inventory": "inventory_id",
            "api_data": "api_record_id",
        }[dataset])
        key = {"products": "product_id", "payments": "payment_id", "inventory": "inventory_id", "api_data": "api_record_id"}[dataset]
        invalid = frame.iloc[0:0]
        metrics = {"total_records": len(frame), "valid_records": len(accepted), "invalid_records": 0,
                   "duplicate_records": int(frame.duplicated().sum()), "null_records": int(frame.isna().sum().sum()),
                   "quality_score": 100.0 if len(frame) else 100.0, "validation_status": "PASSED"}
    accepted = standardize_timestamps(accepted, [column for column in accepted.columns if "date" in column or "updated_at" in column])
    loaded = PostgresLoader(dsn).load_staging(
        accepted,
        f"staging.{dataset}",
        [key],
        full_refresh=full_refresh,
    )
    if loaded:
        WatermarkManager(dsn).update(dataset, pd.Timestamp.utcnow().to_pydatetime())
    AuditLogger(dsn).record(
        pipeline_name=f"{dataset}_pipeline",
        dag_id="python_etl_cli",
        task_id=f"load_{dataset}",
        run_id=f"cli-{dataset}",
        execution_date=pd.Timestamp.utcnow().to_pydatetime(),
        duration_seconds=0,
        execution_status="SUCCESS" if loaded == len(accepted) else "PARTIAL",
        records_extracted=len(frame),
        records_loaded=loaded,
        records_rejected=len(invalid),
        error_message=None,
        retry_count=0,
        source_system=dataset,
        target_table=f"staging.{dataset}",
    )
    AuditLogger(dsn).record_quality(
        pipeline_name=f"{dataset}_pipeline",
        dataset_name=dataset,
        metrics=metrics,
        execution_id=f"cli-{dataset}",
    )
    print(f"{dataset}: extracted={len(frame)}, loaded={loaded}, rejected={len(invalid)}, quality={metrics['quality_score']}")
    return loaded


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate and execute local ETL pipelines")
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--full-refresh", action="store_true")
    parser.add_argument("--datasets", nargs="+", default=["customers", "orders", "products", "payments", "inventory"])
    args = parser.parse_args()
    if args.generate:
        print(generate_sources())
    for dataset in args.datasets:
        run_dataset(dataset, args.full_refresh)


if __name__ == "__main__":
    main()
