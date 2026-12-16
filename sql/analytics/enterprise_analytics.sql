-- Daily revenue
select date_trunc('day', order_date) as revenue_date,
       sum(total_amount) as gross_revenue,
       count(*) as orders
from analytics.fact_orders
group by 1
order by 1;

-- Monthly revenue
select to_char(order_date, 'YYYY-MM') as month,
       sum(total_amount) as revenue
from analytics.fact_orders
group by 1
order by 1;

-- Customer lifetime value
select c.customer_id,
       c.first_name,
       c.last_name,
       sum(o.total_amount) as lifetime_value,
       count(o.order_id) as lifetime_orders
from analytics.dim_customers c
join analytics.fact_orders o
  on c.customer_key = o.customer_key
where c.is_current
group by c.customer_id, c.first_name, c.last_name;

-- Average order value
select
    avg(total_amount) as average_order_value,
    percentile_cont(0.5) within group (order by total_amount) as median_order_value
from analytics.fact_orders;

-- Regional sales
select
    w.region,
    sum(i.available_quantity) as available_units,
    sum(i.reserved_quantity) as reserved_units
from analytics.fact_inventory i
join analytics.dim_warehouse w
  on w.warehouse_key = i.warehouse_key
group by w.region
order by available_units desc;

-- Payment reconciliation
select
    payment_status,
    count(*) as payment_count,
    sum(payment_amount) as payment_amount
from analytics.fact_payments
group by payment_status
order by payment_amount desc;

-- Order fulfillment
select
    order_status,
    payment_status,
    count(*) as order_count,
    sum(total_amount) as order_value
from analytics.fact_orders
group by order_status, payment_status
order by order_value desc;
