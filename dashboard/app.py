import os

import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine, text


st.set_page_config(page_title="Enterprise ETL Operations", layout="wide")
st.title("Enterprise ETL/ELT Pipeline Operations")

dsn = os.getenv("WAREHOUSE_DSN", "postgresql://etl_user:etl_password@localhost:5433/etl_warehouse")

try:
    engine = create_engine(dsn)
    with engine.connect() as connection:
        runs = pd.read_sql(text("""
            select pipeline_name, dag_id, task_id, run_id, execution_date,
                   start_timestamp, end_timestamp, duration_seconds,
                   execution_status, records_extracted, records_loaded,
                   records_rejected, error_message, source_system
            from audit.pipeline_executions
            order by start_timestamp desc
            limit 500
        """), connection)
        quality = pd.read_sql(text("""
            select pipeline_name, dataset_name, total_records, valid_records,
                   invalid_records, duplicate_records, null_records,
                   quality_score, validation_status, created_at
            from audit.data_quality_results
            order by created_at desc
            limit 500
        """), connection)
        freshness = pd.read_sql(text("""
            select dataset_name, source_system, target_table, format,
                   freshness_timestamp, is_active
            from audit.dataset_registry
        """), connection)
except Exception as exc:
    st.error(f"Warehouse unavailable: {exc}")
    st.stop()

successes = int(runs.loc[runs["execution_status"].eq("SUCCESS")].shape[0]) if not runs.empty else 0
failures = int(runs.loc[runs["execution_status"].ne("SUCCESS")].shape[0]) if not runs.empty else 0
loaded = int(runs["records_loaded"].fillna(0).sum()) if not runs.empty else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Pipeline Runs", len(runs))
col2.metric("Successful Tasks", successes)
col3.metric("Failed Tasks", failures)
col4.metric("Records Loaded", loaded)

st.subheader("Recent Pipeline Runs")
st.dataframe(runs, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Task Success and Failure")
    if not runs.empty:
        status_counts = runs["execution_status"].fillna("UNKNOWN").value_counts().reset_index()
        status_counts.columns = ["status", "count"]
        st.plotly_chart(px.pie(status_counts, names="status", values="count"), use_container_width=True)
with right:
    st.subheader("Pipeline Duration")
    if not runs.empty:
        st.plotly_chart(
            px.bar(runs.dropna(subset=["duration_seconds"]).sort_values("start_timestamp"),
                   x="pipeline_name", y="duration_seconds", color="execution_status"),
            use_container_width=True,
        )

st.subheader("Data Quality Results")
st.dataframe(quality, use_container_width=True)
if not quality.empty:
    st.plotly_chart(
        px.bar(quality, x="dataset_name", y=["valid_records", "invalid_records"], barmode="group"),
        use_container_width=True,
    )

st.subheader("Source-to-Target Freshness")
st.dataframe(freshness, use_container_width=True)
