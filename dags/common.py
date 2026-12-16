import os
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator


DEFAULT_ARGS = {
    "owner": "data-platform",
    "depends_on_past": False,
    "retries": 3,
    "retry_delay": timedelta(minutes=2),
    "retry_exponential_backoff": True,
    "max_retry_delay": timedelta(minutes=10),
    "email_on_failure": False,
}


def load_dataset(dataset: str, full_refresh: bool = False, **context):
    from run_pipeline import run_dataset
    return run_dataset(dataset, full_refresh)


def audit_success(pipeline_name: str, **context):
    import os
    from src.audit.audit import AuditLogger
    dsn = os.getenv("WAREHOUSE_DSN", "postgresql://etl_user:etl_password@warehouse:5432/etl_warehouse")
    ti = context["ti"]
    result = ti.xcom_pull(task_ids=context["task"].task_id)
    AuditLogger(dsn).record(
        pipeline_name=pipeline_name,
        dag_id=context["dag"].dag_id,
        task_id=context["task"].task_id,
        run_id=context["run_id"],
        execution_date=context["logical_date"],
        duration_seconds=0,
        execution_status="SUCCESS",
        records_extracted=int(result or 0),
        records_loaded=int(result or 0),
        records_rejected=0,
        error_message=None,
        retry_count=ti.try_number - 1,
        source_system=dataset_source(pipeline_name),
        target_table=f"staging.{pipeline_name.replace('_pipeline', '')}",
    )


def dataset_source(pipeline_name: str) -> str:
    return pipeline_name.replace("_pipeline", "")
