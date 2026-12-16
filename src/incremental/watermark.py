from sqlalchemy import create_engine, text


class WatermarkManager:
    def __init__(self, dsn: str):
        self.engine = create_engine(dsn)

    def get(self, pipeline_name: str):
        with self.engine.connect() as connection:
            result = connection.execute(
                text("SELECT last_successful_timestamp FROM audit.watermarks WHERE pipeline_name=:name"),
                {"name": pipeline_name},
            ).scalar_one_or_none()
        return result

    def update(self, pipeline_name: str, timestamp) -> None:
        sql = text(
            """
            INSERT INTO audit.watermarks (pipeline_name, last_successful_timestamp, last_run_status, updated_at)
            VALUES (:name, :timestamp, 'SUCCESS', now())
            ON CONFLICT (pipeline_name) DO UPDATE SET
              last_successful_timestamp=EXCLUDED.last_successful_timestamp,
              last_run_status='SUCCESS',
              updated_at=now()
            """
        )
        with self.engine.begin() as connection:
            connection.execute(sql, {"name": pipeline_name, "timestamp": timestamp})
