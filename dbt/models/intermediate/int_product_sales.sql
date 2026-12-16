select
    p.product_id,
    p.product_name,
    p.category,
    p.brand,
    p.unit_price,
    p.cost_price,
    count(s.order_id) as sold_order_count,
    coalesce(sum(s.sales_amount), 0) as gross_sales,
    coalesce(sum(s.sales_amount - p.cost_price), 0) as estimated_gross_profit
from {{ ref('stg_products') }} p
left join {{ ref('fact_sales') }} s
  on p.product_id = s.product_id
group by
    p.product_id,
    p.product_name,
    p.category,
    p.brand,
    p.unit_price,
    p.cost_price
