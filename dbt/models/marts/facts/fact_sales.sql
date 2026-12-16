select
    o.order_id,
    p.product_id,
    c.customer_key,
    to_char(o.order_date, 'YYYYMMDD')::integer as date_key,
    1 as quantity,
    o.total_amount as sales_amount
from {{ ref('stg_orders') }} o
join {{ ref('dim_customers') }} c
  on c.customer_id = o.customer_id
cross join {{ ref('stg_products') }} p
where c.is_current
  and p.product_id = ((o.order_id % (select count(*) from {{ ref('stg_products') }})) + 5001)
