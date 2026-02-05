* Overview:
This project implements an end-to-end data engineering pipeline for product analytics using Apache Spark (PySpark) and Spark SQL on the Instacart Market Basket dataset.
The goal is to determine how raw, multi-table data can be transformed into reliable, analytics ready datasets what support:
 1. product metrices (DAU, orders per user, reorder etc)
 2. cohort and retention analysis
 3. experiment ready user feature tables

 The pipeline follows a lakehouse pattern (bronze , silver, gold)

* Architecture:
 1. Raw files
 2. Bronze Layer (raw ingest, schema enforcement)
 3. Silver Layer (cleaned, conformed, deduplicated)
 4. Gold Later 
    a. Dimension tables
    b. Fact tables
    c. Metrics tables
    d. Experiment ready feature tables

* Dataset:
Instacart Market Basket dataset containing user-level grocery ordering behavior across multiple relational tables:
1. orders
2. orders_products__prior
3. products
4. aisles
5. departments

* Data Model (Gold Layer):

1. Dimension Tables:
    a. dim_users: unique users
    b. dim_products: products enriched with aisle and department attributes

2. Fact Tables:
    a. fact_orders: order-level facts
    b. fact_order_items: item-level facts

* Metrics Tables:
The pipeline produces following metrics table using Spark SQL:

1. Daily active users (DAU)
2. Orders per User
3. Reorder Rate
4. Cohort Retention (proxy based on order sequence)

* Experiment Ready User Feature Dataset:

The project generates a user-level feature table suitable for experimentation:

exp_user_feature_daily:
1. basket size per order
2. number of unique products
3. reorder rate per order
4. rolling averages over recent orders

These are commonly used for A/B testing and product experimentation.

* Data Quality and Reliability:

The pipeline enforces basic data quality guarantees to ensure reliable and reproducible analytics:
1. non-null primary keys
2. deduplication of fact tables
3. referential integrity between fact and dimension tables
4. metric sanity checks

How to Run:

1. Set up environment:
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
2. Place raw data:
   Download the Instacart dataset and place CSV files in:
   data/raw/
3. Run the pipeline:
   python -m src.run_all
4. Run SQL metrics (example):
   python -m src.run_sql_metrics

* Project Structure:
instacart-product-analytics-spark-sql/
├─ data/
│  ├─ raw/
│  ├─ bronze/
│  ├─ silver/
│  └─ gold/
├─ src/
│  ├─ bronze_ingest.py
│  ├─ silver_conform.py
│  ├─ gold_build.py
│  ├─ run_all.py
│  └─ spark.py
├─ sql/
│  ├─ metrics_dau.sql
│  ├─ metrics_orders_daily.sql
│  └─ metrics_reorder_rate_daily.sql
└─ README.md

* Why This Project
This project demonstrates:
1. building scalable Spark-based ETL pipelines
2. designing analytics-friendly data models
3. producing metrics and experiment-ready datasets
4. applying data quality checks for reliable analytics

It closely mirrors data engineering work required to support product analytics
and experimentation in large-scale environments.


* Future Improvements
1. Add incremental processing
2. Add automated metric tests
3. Add dashboard visualizations


* Author
Jannatul Ferdous
Ph.D. in Computer Science | Data Engineering & Analytics