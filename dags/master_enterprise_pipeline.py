from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.trigger_dagrun import TriggerDagRunOperator
from airflow.utils.dates import days_ago

from common import DEFAULT_ARGS


with DAG(
    dag_id="master_enterprise_pipeline",
    description="Orchestrate all enterprise data pipelines",
    default_args=DEFAULT_ARGS,
    schedule_interval="0 4 * * *",
    start_date=days_ago(2),
    catchup=False,
    tags=["master", "orchestration"],
) as dag:
    customer = TriggerDagRunOperator(task_id="trigger_customer_pipeline", trigger_dag_id="customer_data_pipeline", wait_for_completion=True)
    order = TriggerDagRunOperator(task_id="trigger_order_pipeline", trigger_dag_id="order_data_pipeline", wait_for_completion=True)
    product = TriggerDagRunOperator(task_id="trigger_product_inventory_pipeline", trigger_dag_id="product_inventory_pipeline", wait_for_completion=True)
    payment = TriggerDagRunOperator(task_id="trigger_payment_pipeline", trigger_dag_id="payment_pipeline", wait_for_completion=True)

    customer >> [order, product]
    [order, product] >> payment
