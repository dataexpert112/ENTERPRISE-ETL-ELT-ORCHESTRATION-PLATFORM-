import pandas as pd
from sqlalchemy import create_engine


class PostgresExtractor:
    def __init__(self, dsn: str):
        self.engine = create_engine(dsn)

    def extract(self, query: str, params: dict | None = None) -> pd.DataFrame:
        with self.engine.connect() as connection:
            return pd.read_sql_query(query, connection, params=params)
