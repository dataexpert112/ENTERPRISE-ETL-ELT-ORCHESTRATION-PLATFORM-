from datetime import timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

from common import DEFAULT_ARGS, audit_success, load_dataset


with DAG(
    dag_id="order_data_pipeline",
    description="Extract, cleanse, validate, and load orders",
    default_args=DEFAULT_ARGS,
    schedule_interval="*/30 * * * *",
    start_date=days_ago(2),
    dagrun_timeout=timedelta(hours=2),
    catchup=False,
    tags=["order", "etl"],
) as dag:
    extract = PythonOperator(task_id="extract_order_data", python_callable=load_dataset, op_kwargs={"dataset": "orders"})
    cleanse = PythonOperator(task_id="validate_and_cleanse_orders", python_callable=load_dataset, op_kwargs={"dataset": "orders"})
    audit = PythonOperator(task_id="update_audit_metadata", python_callable=audit_success,
                           op_kwargs={"pipeline_name": "orders_pipeline"})
    extract >> cleanse >> audit
