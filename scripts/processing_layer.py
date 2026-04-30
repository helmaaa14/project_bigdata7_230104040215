from pyspark.sql import SparkSession
from pyspark.sql.functions import col
import os
import time

start_time = time.time()
print("=" * 40)
print("  PROCESSING LAYER STARTED")
print("=" * 40)

spark = SparkSession.builder \
    .appName("ProcessingLayer") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

print("Loading raw CSV...")
df = spark.read.option("header", True).csv("data/raw/ecommerce_orders.csv")

df_clean = df.withColumn("quantity", col("quantity").cast("int")) \
             .withColumn("price", col("price").cast("double")) \
             .withColumn("total_amount", col("total_amount").cast("double"))

df_clean = df_clean.dropna()
df_clean = df_clean.filter(col("status") == "completed")

print(f"Total clean records: {df_clean.count()}")
df_clean.show(5)

df_clean.write.mode("overwrite").parquet("data/clean/parquet/")
print("Clean data saved to data/clean/parquet/")

spark.stop()
end_time = time.time()
print(f"Processing done in {round(end_time - start_time, 2)} sec")
