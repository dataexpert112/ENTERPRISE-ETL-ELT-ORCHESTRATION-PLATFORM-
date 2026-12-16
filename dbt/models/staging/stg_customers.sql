select
    customer_id,
    initcap(trim(first_name)) as first_name,
    initcap(trim(last_name)) as last_name,
    lower(trim(email)) as email,
    phone,
    trim(city) as city,
    upper(trim(state)) as state,
    upper(trim(country)) as country,
    registration_date,
    updated_at
from {{ source('staging', 'customers') }}
where customer_id is not null
