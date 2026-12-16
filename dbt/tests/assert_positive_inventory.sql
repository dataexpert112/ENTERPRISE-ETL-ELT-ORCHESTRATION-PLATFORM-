select *
from {{ ref('stg_inventory') }}
where available_quantity < 0
