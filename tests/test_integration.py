import os

import pytest
from sqlalchemy import create_engine


def test_postgres_connectivity_when_available():
    dsn = os.getenv("WAREHOUSE_DSN")
    if not dsn:
        pytest.skip("WAREHOUSE_DSN is not configured")
    engine = create_engine(dsn)
    with engine.connect() as connection:
        assert connection.exec_driver_sql("select 1").scalar() == 1
