select
    to_char(d, 'YYYYMMDD')::integer as date_key,
    d::date as date_day,
    extract(year from d)::integer as year,
    extract(quarter from d)::integer as quarter,
    extract(month from d)::integer as month,
    to_char(d, 'Month') as month_name,
    extract(week from d)::integer as week,
    extract(dow from d)::integer as day_of_week,
    to_char(d, 'Day') as day_name
from generate_series('2024-01-01'::date, '2027-12-31'::date, '1 day') d
