# Architecture

The platform separates extraction, quality gates, warehouse loading, dbt ELT, audit metadata, orchestration, and presentation.

## Warehouse schemas

- `raw`: source landing tables
- `staging`: keyed operational ingestion tables
- `intermediate`: reusable joins and reconciliation models
- `analytics`: fact and dimension models
- `audit`: execution, dependency, watermark, quality, registry, and lineage metadata

## Star schema

```mermaid
erDiagram
  FACT_ORDERS ||--|| DIM_CUSTOMERS : customer
  FACT_ORDERS ||--|| DIM_DATE : order_date
  FACT_SALES ||--|| DIM_CUSTOMERS : customer
  FACT_SALES ||--|| DIM_PRODUCTS : product
  FACT_SALES ||--|| DIM_DATE : date
  FACT_PAYMENTS ||--|| FACT_ORDERS : order
  FACT_INVENTORY ||--|| DIM_PRODUCTS : product
  FACT_INVENTORY ||--|| DIM_WAREHOUSE : warehouse
```
