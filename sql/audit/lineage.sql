insert into audit.dataset_registry
    (dataset_name, source_system, target_table, source_path, format, freshness_timestamp)
values
    ('customers', 'customer_database', 'staging.customers', 'data/generated/customers.csv', 'CSV', now()),
    ('orders', 'order_management', 'staging.orders', 'data/generated/orders.csv', 'CSV', now()),
    ('products', 'product_database', 'staging.products', 'data/generated/products.csv', 'CSV', now()),
    ('payments', 'payment_system', 'staging.payments', 'data/generated/payments.csv', 'CSV', now()),
    ('inventory', 'inventory_system', 'staging.inventory', 'data/generated/inventory.csv', 'CSV', now()),
    ('api_data', 'external_rest_api', 'raw.api_data', 'data/generated/api_data.json', 'JSON', now())
on conflict (dataset_name) do update set
    source_system = excluded.source_system,
    target_table = excluded.target_table,
    source_path = excluded.source_path,
    format = excluded.format,
    freshness_timestamp = now();

insert into audit.lineage
    (pipeline_name, source_dataset, extraction_process, transformation_model, target_table)
values
    ('customer_data_pipeline', 'customers', 'CsvExtractor', 'stg_customers', 'analytics.dim_customers'),
    ('order_data_pipeline', 'orders', 'CsvExtractor', 'stg_orders', 'analytics.fact_orders'),
    ('product_inventory_pipeline', 'products', 'CsvExtractor', 'stg_products', 'analytics.dim_products'),
    ('payment_pipeline', 'payments', 'CsvExtractor', 'stg_payments', 'analytics.fact_payments'),
    ('product_inventory_pipeline', 'inventory', 'CsvExtractor', 'stg_inventory', 'analytics.fact_inventory');
