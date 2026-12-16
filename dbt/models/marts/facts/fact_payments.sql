select
    payment_id,
    order_id,
    payment_method,
    payment_amount,
    payment_status,
    transaction_date
from {{ ref('stg_payments') }}
