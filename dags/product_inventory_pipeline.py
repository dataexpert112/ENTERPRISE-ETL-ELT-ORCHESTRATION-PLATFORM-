from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

from common import DEFAULT_ARGS, audit_success, load_dataset


with DAG(
    dag_id="product_inventory_pipeline",
    description="Load product and inventory source datasets",
    default_args=DEFAULT_ARGS,
    schedule_interval="0 3 * * *",
    start_date=days_ago(2),
    catchup=False,
    tags=["product", "inventory", "etl"],
) as dag:
    products = PythonOperator(task_id="extract_products", python_callable=load_dataset, op_kwargs={"dataset": "products"})
    inventory = PythonOperator(task_id="extract_inventory", python_callable=load_dataset, op_kwargs={"dataset": "inventory"})
    audit = PythonOperator(task_id="update_execution_status", python_callable=audit_success,
                           op_kwargs={"pipeline_name": "product_inventory_pipeline"})
    [products, inventory] >> audit
