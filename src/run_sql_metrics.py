from src.spark import get_spark

def main(gold_dir="data/gold"):
    spark = get_spark()

    fact_orders = spark.read.parquet(f"{gold_dir}/fact_orders")
    fact_orders.createOrReplaceTempView("fact_orders")

    fact_order_items = spark.read.parquet(f"{gold_dir}/fact_order_items")
    fact_order_items.createOrReplaceTempView("fact_order_items")

    dim_products = spark.read.parquet(f"{gold_dir}/dim_products")
    dim_products.createOrReplaceTempView("dim_products")

    
    # query = open("sql/metrics_dau.sql").read()
    # dau = spark.sql(query)
    # dau.show(7, truncate=False)

    # query = open("sql/metrics_order_per_hour.sql").read()
    # oph = spark.sql(query)
    # oph.show(10, truncate=False)

    # query = open("sql/metrics_orders_daily.sql").read()
    # od = spark.sql(query)
    # od.show(10, truncate=False)

    # query = open("sql/metrics_reorder_rate_daily.sql").read()
    # rrd = spark.sql(query)
    # rrd.show(10, truncate=False)

    # query = open("sql/metrics_reorder_rate_dept.sql").read()
    # rrdpt = spark.sql(query)
    # rrdpt.show(10, truncate=False)

    # query = open("sql/metrics_top10_reorder.sql").read()
    # ttr = spark.sql(query)
    # ttr.show(10, truncate=False)

    # query = open("sql/metrics_user_order_rank.sql").read()
    # uor = spark.sql(query)
    # uor.show(10, truncate=False)

    query = open("sql/metrics_retention_weekly.sql").read()
    rw = spark.sql(query)
    rw.show(20, truncate=False)
    
    query = open("sql/exp_user_features_daily.sql").read()
    euf = spark.sql(query)
    euf.show(10, truncate=False)

    
if __name__ == "__main__":
    main()