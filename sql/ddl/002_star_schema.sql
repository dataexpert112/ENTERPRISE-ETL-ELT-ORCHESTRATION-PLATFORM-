CREATE TABLE IF NOT EXISTS analytics.dim_customers (
  customer_key BIGSERIAL PRIMARY KEY,
  customer_id BIGINT UNIQUE,
  first_name TEXT,
  last_name TEXT,
  email TEXT,
  city TEXT,
  state TEXT,
  country TEXT,
  effective_start_date DATE,
  effective_end_date DATE,
  is_current BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS analytics.dim_products (
  product_key BIGSERIAL PRIMARY KEY,
  product_id BIGINT,
  product_name TEXT,
  category TEXT,
  subcategory TEXT,
  brand TEXT,
  unit_price NUMERIC(18,2),
  effective_start_date DATE,
  effective_end_date DATE,
  is_current BOOLEAN DEFAULT TRUE,
  UNIQUE(product_id, effective_start_date)
);

CREATE TABLE IF NOT EXISTS analytics.dim_warehouse (
  warehouse_key BIGSERIAL PRIMARY KEY,
  warehouse_id BIGINT UNIQUE,
  warehouse_name TEXT,
  region TEXT,
  country TEXT
);

CREATE TABLE IF NOT EXISTS analytics.dim_date (
  date_key INTEGER PRIMARY KEY,
  date_day DATE UNIQUE,
  year INTEGER,
  quarter INTEGER,
  month INTEGER,
  month_name TEXT,
  week INTEGER,
  day_of_week INTEGER,
  day_name TEXT
);

CREATE TABLE IF NOT EXISTS analytics.fact_orders (
  order_key BIGSERIAL PRIMARY KEY,
  order_id BIGINT UNIQUE,
  customer_key BIGINT REFERENCES analytics.dim_customers(customer_key),
  order_date_key INTEGER REFERENCES analytics.dim_date(date_key),
  order_status TEXT,
  payment_status TEXT,
  total_amount NUMERIC(18,2)
);

CREATE TABLE IF NOT EXISTS analytics.fact_sales (
  sales_key BIGSERIAL PRIMARY KEY,
  order_id BIGINT,
  product_id BIGINT,
  customer_key BIGINT,
  date_key INTEGER,
  quantity INTEGER DEFAULT 1,
  sales_amount NUMERIC(18,2)
);

CREATE TABLE IF NOT EXISTS analytics.fact_payments (
  payment_key BIGSERIAL PRIMARY KEY,
  payment_id BIGINT UNIQUE,
  order_id BIGINT,
  payment_method TEXT,
  payment_amount NUMERIC(18,2),
  payment_status TEXT,
  transaction_date_key INTEGER
);

CREATE TABLE IF NOT EXISTS analytics.fact_inventory (
  inventory_key BIGSERIAL PRIMARY KEY,
  inventory_id BIGINT UNIQUE,
  product_id BIGINT,
  warehouse_key BIGINT REFERENCES analytics.dim_warehouse(warehouse_key),
  available_quantity INTEGER,
  reserved_quantity INTEGER,
  snapshot_date DATE
);
