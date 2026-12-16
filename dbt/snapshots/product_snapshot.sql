{% snapshot product_snapshot %}
{{
  config(
    target_schema='snapshots',
    unique_key='product_id',
    strategy='timestamp',
    updated_at='updated_at',
    invalidate_hard_deletes=true
  )
}}
select * from {{ ref('stg_products') }}
{% endsnapshot %}
