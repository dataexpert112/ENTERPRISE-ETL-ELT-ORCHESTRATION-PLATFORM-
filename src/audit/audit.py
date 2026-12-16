from sqlalchemy import text
from sqlalchemy import create_engine


class AuditLogger:
    def __init__(self, dsn: str):
        self.engine = create_engine(dsn)

    def record(self, **values) -> int:
        sql = text(
            """
            INSERT INTO audit.pipeline_executions
            (pipeline_name, dag_id, task_id, run_id, execution_date, end_timestamp,
             duration_seconds, execution_status, records_extracted, records_loaded,
             records_rejected, error_message, retry_count, source_system, target_table)
            VALUES
            (:pipeline_name, :dag_id, :task_id, :run_id, :execution_date, now(),
             :duration_seconds, :execution_status, :records_extracted, :records_loaded,
             :records_rejected, :error_message, :retry_count, :source_system, :target_table)
            RETURNING id
            """
        )
        with self.engine.begin() as connection:
            return connection.execute(sql, values).scalar_one()

    def record_quality(self, pipeline_name: str, dataset_name: str, metrics: dict, execution_id: str = "") -> None:
        sql = text(
            """
            INSERT INTO audit.data_quality_results
            (pipeline_name, dataset_name, execution_id, total_records, valid_records,
             invalid_records, duplicate_records, null_records, quality_score, validation_status)
            VALUES
            (:pipeline_name, :dataset_name, :execution_id, :total_records, :valid_records,
             :invalid_records, :duplicate_records, :null_records, :quality_score, :validation_status)
            """
        )
        params = {"pipeline_name": pipeline_name, "dataset_name": dataset_name, "execution_id": execution_id, **metrics}
        with self.engine.begin() as connection:
            connection.execute(sql, params)
