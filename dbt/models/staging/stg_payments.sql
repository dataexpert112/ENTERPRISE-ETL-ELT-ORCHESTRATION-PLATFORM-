select
    payment_id,
    order_id,
    upper(payment_method) as payment_method,
    cast(payment_amount as numeric(18,2)) as payment_amount,
    upper(payment_status) as payment_status,
    transaction_date,
    updated_at
from {{ source('staging', 'payments') }}
where payment_id is not null
  and order_id is not null
