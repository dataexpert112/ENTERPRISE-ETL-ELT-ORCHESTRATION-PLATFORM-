select distinct
    warehouse_id,
    'Warehouse ' || warehouse_id as warehouse_name,
    case warehouse_id
        when 1 then 'West'
        when 2 then 'Central'
        when 3 then 'East'
        else 'International'
    end as region,
    'USA' as country
from {{ ref('stg_inventory') }}
