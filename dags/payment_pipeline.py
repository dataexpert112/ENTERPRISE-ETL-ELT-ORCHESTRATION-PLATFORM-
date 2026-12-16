from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

from common import DEFAULT_ARGS, audit_success, load_dataset


with DAG(
    dag_id="payment_pipeline",
    description="Validate and load payment transactions",
    default_args=DEFAULT_ARGS,
    schedule_interval="*/20 * * * *",
    start_date=days_ago(2),
    catchup=False,
    tags=["payment", "etl"],
) as dag:
    payments = PythonOperator(task_id="extract_payments", python_callable=load_dataset, op_kwargs={"dataset": "payments"})
    audit = PythonOperator(task_id="update_audit_metadata", python_callable=audit_success,
                           op_kwargs={"pipeline_name": "payments_pipeline"})
    payments >> audit
