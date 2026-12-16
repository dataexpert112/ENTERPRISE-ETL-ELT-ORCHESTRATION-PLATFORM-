import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    warehouse_dsn: str = os.getenv(
        "WAREHOUSE_DSN",
        "postgresql://etl_user:etl_password@localhost:5433/etl_warehouse",
    )
    data_dir: str = os.getenv("DATA_DIR", "data/generated")
    quarantine_dir: str = os.getenv("QUARANTINE_DIR", "data/quarantine")

