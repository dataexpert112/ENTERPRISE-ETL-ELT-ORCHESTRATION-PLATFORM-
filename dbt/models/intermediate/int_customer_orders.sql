select
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    o.order_id,
    o.order_date,
    o.total_amount,
    o.order_status,
    o.payment_status
from {{ ref('stg_customers') }} c
join {{ ref('stg_orders') }} o
  on c.customer_id = o.customer_id
