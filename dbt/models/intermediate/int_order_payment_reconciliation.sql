select
    o.order_id,
    o.total_amount as order_amount,
    coalesce(sum(p.payment_amount), 0) as captured_payments,
    o.total_amount - coalesce(sum(p.payment_amount), 0) as reconciliation_delta,
    case
        when abs(o.total_amount - coalesce(sum(p.payment_amount), 0)) < 0.01 then 'RECONCILED'
        else 'INVESTIGATE'
    end as reconciliation_status
from {{ ref('stg_orders') }} o
left join {{ ref('stg_payments') }} p
  on o.order_id = p.order_id
where p.payment_status in ('AUTHORIZED', 'CAPTURED', 'REFUNDED')
group by o.order_id, o.total_amount
