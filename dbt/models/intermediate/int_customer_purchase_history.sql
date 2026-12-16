select
    c.customer_id,
    c.first_name,
    c.last_name,
    o.order_id,
    o.order_date,
    o.total_amount,
    sum(o.total_amount) over (
        partition by c.customer_id
        order by o.order_date
        rows between unbounded preceding and current row
    ) as cumulative_customer_spend,
    count(o.order_id) over (
        partition by c.customer_id
        order by o.order_date
        rows between unbounded preceding and current row
    ) as cumulative_order_count
from {{ ref('stg_customers') }} c
join {{ ref('stg_orders') }} o
  on c.customer_id = o.customer_id
