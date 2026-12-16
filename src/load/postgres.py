from contextlib import contextmanager
from typing import Iterable

import pandas as pd
from sqlalchemy import create_engine, text


class PostgresLoader:
    def __init__(self, dsn: str):
        self.engine = create_engine(dsn)

    @contextmanager
    def transaction(self):
        with self.engine.begin() as connection:
            yield connection

    def load_staging(
        self,
        frame: pd.DataFrame,
        table: str,
        key_columns: list[str],
        full_refresh: bool = False,
    ) -> int:
        if frame.empty:
            return 0
        with self.engine.begin() as connection:
            if full_refresh:
                connection.execute(text(f"TRUNCATE TABLE {table}"))
            temp_table = f"_tmp_{table.rsplit('.', 1)[-1]}"
            frame.to_sql(temp_table, connection, if_exists="replace", index=False)
            columns = ", ".join(frame.columns)
            conflict = ", ".join(key_columns)
            assignments = ", ".join(
                f"{column}=EXCLUDED.{column}"
                for column in frame.columns
                if column not in key_columns
            )
            sql = (
                f"INSERT INTO {table} ({columns}) SELECT {columns} FROM {temp_table} "
                f"ON CONFLICT ({conflict}) DO UPDATE SET {assignments}"
            )
            connection.execute(text(sql))
            connection.execute(text(f"DROP TABLE {temp_table}"))
        return len(frame)
