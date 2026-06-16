import sys
sys.path.append(r"C:\Users\User\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages")

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, max, min, sum as _sum, col

print("🚀 WeatherSpark Project Started!")

spark = SparkSession.builder.appName("Weather").getOrCreate()
df = spark.read.option("header", "true").csv("weather.csv")

print("\n📊 All Data:")
df.show()

print("\n🌡️ Average Max Temperature by City:")
df.groupBy("city").avg("temp_max").show()

print("\n🔥 Maximum Temperature by City:")
df.groupBy("city").max("temp_max").show()

print("\n🌧️ Total Precipitation by City:")
df.groupBy("city").sum("precipitation").orderBy(col("sum(precipitation)").desc()).show()

print("\n❄️ Minimum Temperature by City:")
df.groupBy("city").min("temp_min").show()

spark.stop()
print("\n✅ Analysis Complete!")