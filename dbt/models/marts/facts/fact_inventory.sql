select
    {{ dbt_utils_generate_surrogate_key(['product_id', 'warehouse_id', 'snapshot_date']) }} as inventory_key,
    product_id,
    warehouse_id,
    available_quantity,
    reserved_quantity,
    snapshot_date
from {{ ref('stg_inventory') }}
