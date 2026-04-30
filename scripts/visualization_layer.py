from pyspark.sql import SparkSession
import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

spark = SparkSession.builder \
    .appName("VisualizationLayer") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

df = spark.read.parquet("data/clean/parquet/")

# Chart 1: Revenue per Category
category_df = df.groupBy("category") \
    .sum("total_amount") \
    .toPandas()
category_df = category_df.sort_values("sum(total_amount)", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(category_df["category"], category_df["sum(total_amount)"],
        color=["#2196F3", "#4CAF50", "#FF9800", "#F44336"])
plt.xticks(rotation=45, ha='right')
plt.title("Revenue per Category\nHelma Afifah | 230104040215")
plt.ylabel("Total Revenue (Rp)")
plt.tight_layout()
plt.savefig("reports/category_revenue.png", dpi=150)
print("Saved: reports/category_revenue.png")

# Chart 2: Top 10 Products
product_df = df.groupBy("product") \
    .sum("quantity") \
    .toPandas()
product_df = product_df.sort_values("sum(quantity)", ascending=False).head(10)

plt.figure(figsize=(8, 5))
plt.barh(product_df["product"], product_df["sum(quantity)"], color="#2196F3")
plt.title("Top 10 Products by Quantity\nHelma Afifah | 230104040215")
plt.xlabel("Total Quantity")
plt.tight_layout()
plt.savefig("reports/top_products.png", dpi=150)
print("Saved: reports/top_products.png")

spark.stop()
print("Visualization layer complete!")
