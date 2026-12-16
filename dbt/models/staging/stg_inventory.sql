select
    inventory_id,
    product_id,
    warehouse_id,
    available_quantity,
    reserved_quantity,
    snapshot_date
from {{ source('staging', 'inventory') }}
where inventory_id is not null
  and available_quantity >= 0
