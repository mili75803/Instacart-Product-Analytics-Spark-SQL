from src.spark import get_spark
def main(silver_dir="data/silver", gold_dir="data/gold"):
    spark = get_spark()

    orders = spark.read.parquet(f"{silver_dir}/orders")
    order_items = spark.read.parquet(f"{silver_dir}/order_items")
    dim_products = spark.read.parquet(f"{silver_dir}/dim_products")

    dim_users = orders.select("user_id").dropDuplicates(["user_id"])

    fact_orders = orders.select(
        "order_id","user_id", "eval_set","order_number",
        "order_dow","order_hour_of_day","days_since_prior_order"
    )

    fact_order_items = order_items.select(
        "order_id", "product_id", "add_to_cart_order","reordered"
    )

    dim_users.write.mode("overwrite").parquet(f"{gold_dir}/dim_users")
    dim_products.write.mode("overwrite").parquet(f"{gold_dir}/dim_products")
    fact_orders.write.mode("overwrite").parquet(f"{gold_dir}/fact_orders")
    fact_order_items.write.mode("overwrite").parquet(f"{gold_dir}/fact_order_items")

    print("Gold tables built")

if __name__ == "__main__":
    main()