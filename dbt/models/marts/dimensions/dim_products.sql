select distinct
    product_id,
    product_name,
    category,
    subcategory,
    brand,
    unit_price,
    current_date as effective_start_date,
    cast(null as date) as effective_end_date,
    true as is_current
from {{ ref('stg_products') }}
