{{ config(materialized='incremental', unique_key='order_id') }}

select
    o.order_id,
    c.customer_key,
    to_char(o.order_date, 'YYYYMMDD')::integer as order_date_key,
    o.order_status,
    o.payment_status,
    o.total_amount,
    o.updated_at
from {{ ref('stg_orders') }} o
join {{ ref('dim_customers') }} c
  on c.customer_id = o.customer_id
where c.is_current
{% if is_incremental() %}
where updated_at > (select max(updated_at) from {{ this }})
{% endif %}
