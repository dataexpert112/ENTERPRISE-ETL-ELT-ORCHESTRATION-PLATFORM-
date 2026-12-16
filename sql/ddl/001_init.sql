CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS intermediate;
CREATE SCHEMA IF NOT EXISTS analytics;
CREATE SCHEMA IF NOT EXISTS audit;
CREATE SCHEMA IF NOT EXISTS snapshots;

CREATE TABLE IF NOT EXISTS staging.customers (
  customer_id BIGINT PRIMARY KEY,
  first_name TEXT,
  last_name TEXT,
  email TEXT,
  phone TEXT,
  city TEXT,
  state TEXT,
  country TEXT,
  registration_date DATE,
  updated_at TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS staging.orders (
  order_id BIGINT PRIMARY KEY,
  customer_id BIGINT NOT NULL,
  order_date TIMESTAMP NOT NULL,
  order_status TEXT,
  total_amount NUMERIC(18,2),
  payment_status TEXT,
  updated_at TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS staging.products (
  product_id BIGINT PRIMARY KEY,
  product_name TEXT,
  category TEXT,
  subcategory TEXT,
  brand TEXT,
  unit_price NUMERIC(18,2),
  cost_price NUMERIC(18,2),
  stock_quantity INTEGER,
  updated_at TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS staging.payments (
  payment_id BIGINT PRIMARY KEY,
  order_id BIGINT NOT NULL,
  payment_method TEXT,
  payment_amount NUMERIC(18,2),
  payment_status TEXT,
  transaction_date TIMESTAMP,
  updated_at TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS staging.inventory (
  inventory_id BIGINT PRIMARY KEY,
  product_id BIGINT NOT NULL,
  warehouse_id BIGINT NOT NULL,
  available_quantity INTEGER,
  reserved_quantity INTEGER,
  snapshot_date DATE
);

CREATE TABLE IF NOT EXISTS audit.pipeline_executions (
  id BIGSERIAL PRIMARY KEY,
  pipeline_name TEXT NOT NULL,
  dag_id TEXT,
  task_id TEXT,
  run_id TEXT,
  execution_date TIMESTAMP,
  start_timestamp TIMESTAMP NOT NULL DEFAULT now(),
  end_timestamp TIMESTAMP,
  duration_seconds NUMERIC(12,3),
  execution_status TEXT NOT NULL,
  records_extracted INTEGER DEFAULT 0,
  records_loaded INTEGER DEFAULT 0,
  records_rejected INTEGER DEFAULT 0,
  error_message TEXT,
  retry_count INTEGER DEFAULT 0,
  source_system TEXT,
  target_table TEXT
);

CREATE TABLE IF NOT EXISTS audit.dataset_registry (
  dataset_name TEXT PRIMARY KEY,
  source_system TEXT,
  target_table TEXT,
  source_path TEXT,
  format TEXT,
  freshness_timestamp TIMESTAMP,
  is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS audit.watermarks (
  pipeline_name TEXT PRIMARY KEY,
  last_successful_timestamp TIMESTAMP,
  last_run_status TEXT,
  updated_at TIMESTAMP NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS audit.data_quality_results (
  id BIGSERIAL PRIMARY KEY,
  pipeline_name TEXT NOT NULL,
  dataset_name TEXT,
  execution_id TEXT,
  total_records INTEGER,
  valid_records INTEGER,
  invalid_records INTEGER,
  duplicate_records INTEGER,
  null_records INTEGER,
  quality_score NUMERIC(6,3),
  validation_status TEXT,
  created_at TIMESTAMP NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS audit.pipeline_dependencies (
  pipeline_name TEXT,
  upstream_pipeline TEXT,
  required BOOLEAN DEFAULT TRUE,
  PRIMARY KEY (pipeline_name, upstream_pipeline)
);

CREATE TABLE IF NOT EXISTS audit.lineage (
  id BIGSERIAL PRIMARY KEY,
  pipeline_name TEXT,
  source_dataset TEXT,
  extraction_process TEXT,
  transformation_model TEXT,
  target_table TEXT,
  pipeline_execution_id TEXT,
  processed_at TIMESTAMP NOT NULL DEFAULT now()
);

