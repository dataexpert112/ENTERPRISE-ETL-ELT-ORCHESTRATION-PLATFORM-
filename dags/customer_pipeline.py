from datetime import timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

from common import DEFAULT_ARGS, audit_success, load_dataset


with DAG(
    dag_id="customer_data_pipeline",
    description="Extract, validate, and load customer data",
    default_args=DEFAULT_ARGS,
    schedule_interval="0 2 * * *",
    start_date=days_ago(2),
    dagrun_timeout=timedelta(hours=2),
    catchup=False,
    tags=["customer", "etl"],
) as dag:
    extract = PythonOperator(
        task_id="extract_customer_records",
        python_callable=load_dataset,
        op_kwargs={"dataset": "customers"},
    )
    audit = PythonOperator(
        task_id="update_audit_metadata",
        python_callable=audit_success,
        op_kwargs={"pipeline_name": "customers_pipeline"},
        trigger_rule="all_success",
    )
    extract >> audit
