select
    order_id,
    customer_id,
    order_date,
    upper(order_status) as order_status,
    cast(total_amount as numeric(18,2)) as total_amount,
    upper(payment_status) as payment_status,
    updated_at
from {{ source('staging', 'orders') }}
where order_id is not null
  and customer_id is not null
  and total_amount >= 0
