from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Initialize Spark session
spark = SparkSession.builder \
    .appName("PySpark Example") \
    .getOrCreate()

# Sample data
data = [
    ("Alice", 34),
    ("Bob", 45),
    ("Cathy", 29),
    ("David", 40)
]

# Define schema
columns = ["Name", "Age"]

# Create DataFrame
df = spark.createDataFrame(data, columns)

# Show DataFrame
print("Original DataFrame:")
df.show()

# Filter rows where Age > 30
filtered_df = df.filter(col("Age") > 30)

print("Filtered DataFrame (Age > 30):")
filtered_df.show()

# Add a new column with Age + 5
updated_df = df.withColumn("AgePlusFive", col("Age") + 5)

print("DataFrame with new column:")
updated_df.show()