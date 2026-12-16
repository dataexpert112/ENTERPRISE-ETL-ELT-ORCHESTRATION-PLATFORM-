select
    product_id,
    trim(product_name) as product_name,
    trim(category) as category,
    trim(subcategory) as subcategory,
    trim(brand) as brand,
    cast(unit_price as numeric(18,2)) as unit_price,
    cast(cost_price as numeric(18,2)) as cost_price,
    stock_quantity,
    updated_at
from {{ source('staging', 'products') }}
where product_id is not null
  and unit_price >= 0
