import importlib.util
from pathlib import Path


def test_all_dag_files_exist():
    dag_dir = Path("dags")
    expected = {
        "customer_pipeline.py",
        "order_pipeline.py",
        "product_inventory_pipeline.py",
        "payment_pipeline.py",
        "master_enterprise_pipeline.py",
    }
    assert expected.issubset({path.name for path in dag_dir.glob("*.py")})
