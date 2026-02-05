from pyspark.sql import functions as F
from src.spark import get_spark
from src.quality_checks import (
    assert_non_null,
    assert_unique,
    assert_fk
)

def main(bronze_dir="data/bronze", silver_dir="data/silver"):
    spark = get_spark()

    orders = spark.read.parquet(f"{bronze_dir}/orders")
    items = spark.read.parquet(f"{bronze_dir}/order_products_prior")
    products = spark.read.parquet(f"{bronze_dir}/products")
    aisles = spark.read.parquet(f"{bronze_dir}/aisles")
    departments  = spark.read.parquet(f"{bronze_dir}/departments")

    orders = (
        orders
        .dropDuplicates(["order_id"])
        .withColumn("days_since_prior_order", F.col("days_since_prior_order").cast("double"))
    )

    items = (
        items.drop_duplicates(["order_id","product_id"])
        .withColumn("reordered", F.col("reordered").cast("int"))
    )

    dim_products = (
        products.join(aisles, "aisle_id", "left")
        .join(departments, "department_id", "left")
        .dropDuplicates(["product_id"])
    )

    #---quality check ---
    assert_non_null(orders, ["order_id", "user_id"])
    assert_unique(orders, ["order_id"])

    assert_non_null(items, ["order_id", "product_id"])
    assert_unique(items, ["order_id", "product_id"])

    assert_fk(items, "order_id", orders, "order_id")
    assert_fk(items, "product_id", dim_products, "product_id")

    orders.write.mode("overwrite").parquet(f"{silver_dir}/orders")
    items.write.mode("overwrite").parquet(f"{silver_dir}/order_items")
    dim_products.write.mode("overwrite").parquet(f"{silver_dir}/dim_products")

    print("Silver confrom complete")

if __name__ == "__main__":
    main()
