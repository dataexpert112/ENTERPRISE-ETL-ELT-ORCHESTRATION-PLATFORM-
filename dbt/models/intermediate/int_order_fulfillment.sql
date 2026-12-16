select
    order_id,
    customer_id,
    order_date,
    order_status,
    payment_status,
    total_amount,
    case
        when order_status = 'DELIVERED' and payment_status = 'PAID' then 'FULFILLED'
        when order_status = 'CANCELLED' then 'CANCELLED'
        when order_status = 'SHIPPED' then 'IN_TRANSIT'
        else 'PENDING'
    end as fulfillment_status
from {{ ref('stg_orders') }}
