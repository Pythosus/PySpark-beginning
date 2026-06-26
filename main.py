from pyspark.sql import SparkSession
import pyspark.sql.functions as F
from pyspark.sql.types import *

spark = SparkSession.builder.appName("Beginning").master("local[*]").getOrCreate()

df = spark.read.csv("data.csv", header=True, inferSchema=True).dropna()
print(df.show(5))
print(df.explain(True))