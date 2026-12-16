select distinct
    customer_id,
    first_name,
    last_name,
    email,
    city,
    state,
    country,
    current_date as effective_start_date,
    cast(null as date) as effective_end_date,
    true as is_current
from {{ ref('stg_customers') }}
