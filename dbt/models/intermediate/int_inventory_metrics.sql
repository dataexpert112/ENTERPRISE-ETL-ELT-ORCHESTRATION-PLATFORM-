select
    i.product_id,
    i.warehouse_id,
    sum(i.available_quantity) as available_quantity,
    sum(i.reserved_quantity) as reserved_quantity,
    sum(i.available_quantity - i.reserved_quantity) as net_available_quantity,
    max(i.snapshot_date) as snapshot_date
from {{ ref('stg_inventory') }} i
group by i.product_id, i.warehouse_id
