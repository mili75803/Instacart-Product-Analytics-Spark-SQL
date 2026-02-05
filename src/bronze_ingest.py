from pyspark.sql import functions as F
from src.spark import get_spark
from src.schemas import (orders_schema, order_products_schema, products_schema, aisles_schema, departments_schema)

def validate_header_schema(spark, path, schema_name):
    df = spark.read.csv(path).option("header", "true")
    expected = set([f.name for f in schema_name.fields])
    observed = set(df.columns)
    missing = expected - observed
    extra = observed - expected

    assert not missing, f"missing columns: {missing}"

def read_csv(spark, path, schema_name):
    return (
        spark.read.format("csv")
        .option("header", "true")
        .schema(schema_name)
        .load(path)
    )

def main(raw_dir="data/raw", bronze_dir="data/bronze"):
    spark = get_spark()
    
    orders = read_csv(spark,f"{raw_dir}/orders.csv", orders_schema)
    prior = read_csv(spark, f"{raw_dir}/order_products__prior.csv", order_products_schema)
    products = read_csv(spark, f"{raw_dir}/products.csv", products_schema)
    aisles = read_csv(spark, f"{raw_dir}/aisles.csv", aisles_schema)
    departments = read_csv(spark, f"{raw_dir}/departments.csv", departments_schema)

    orders = orders.withColumn("ingested_at", F.current_timestamp())
    prior = prior.withColumn("ingested_at", F.current_timestamp())

    orders.write.mode("overwrite").parquet(f"{bronze_dir}/orders")
    prior.write.mode("overwrite").parquet(f"{bronze_dir}/order_products_prior")
    products.write.mode("overwrite").parquet(f"{bronze_dir}/products")
    aisles.write.mode("overwrite").parquet(f"{bronze_dir}/aisles")
    departments.write.mode("overwrite").parquet(f"{bronze_dir}/departments")

    print("Bronze ingest cpmplete")

if __name__ == "__main__":
    main()