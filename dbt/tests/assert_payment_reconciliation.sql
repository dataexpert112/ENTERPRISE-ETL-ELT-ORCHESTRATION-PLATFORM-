select *
from {{ ref('int_order_payment_reconciliation') }}
where reconciliation_status = 'INVESTIGATE'
