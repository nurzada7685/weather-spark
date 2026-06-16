import sys
sys.path.append(r"C:\Users\User\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages")

import streamlit as st
import pandas as pd
import plotly.express as px
from pyspark.sql import SparkSession
from pyspark.sql.types import DoubleType
from pyspark.sql.functions import col

st.set_page_config(
    page_title="WeatherSpark",
    page_icon="🌤️",
    layout="wide"
)

# Title
st.title("🌤️ WeatherSpark")
st.markdown("### Weather Analysis in Major Cities Around the World")
st.markdown("---")

# Load data via Spark
spark = SparkSession.builder.appName("Weather").getOrCreate()
df = spark.read.option("header", "true").csv("weather.csv")

# Convert data types
df = df.withColumn("temp_max", col("temp_max").cast(DoubleType()))
df = df.withColumn("temp_min", col("temp_min").cast(DoubleType()))
df = df.withColumn("precipitation", col("precipitation").cast(DoubleType()))

# Convert to Pandas for plotting
pdf = df.toPandas()

# --- 1. Average temperature by city ---
st.subheader("🌡️ Average Maximum Temperature by City")
avg_temp = pdf.groupby("city")["temp_max"].mean().reset_index()
fig1 = px.bar(
    avg_temp,
    x="city",
    y="temp_max",
    color="city",
    title="Average Temperature",
    labels={"city": "City", "temp_max": "Temperature (°C)"},
    color_discrete_sequence=px.colors.sequential.Plasma
)
st.plotly_chart(fig1, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌧️ Precipitation by City")
    precip = pdf.groupby("city")["precipitation"].sum().reset_index()
    fig2 = px.pie(
        precip,
        values="precipitation",
        names="city",
        title="Precipitation Distribution",
        color_discrete_sequence=px.colors.sequential.Blues_r
    )
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.subheader("❄️ Minimum Temperature")
    min_temp = pdf.groupby("city")["temp_min"].min().reset_index()
    fig3 = px.bar(
        min_temp,
        x="city",
        y="temp_min",
        color="city",
        title="Minimum Temperature",
        labels={"city": "City", "temp_min": "Temperature (°C)"},
        color_discrete_sequence=px.colors.sequential.Teal_r
    )
    st.plotly_chart(fig3, use_container_width=True)

# --- Temperature trend by month ---
st.subheader("📈 Temperature Trend by Month")
pdf["month"] = pd.to_datetime(pdf["date"]).dt.month
monthly = pdf.groupby("month")["temp_max"].mean().reset_index()
fig4 = px.line(
    monthly,
    x="month",
    y="temp_max",
    title="Average Temperature by Month",
    labels={"month": "Month", "temp_max": "Temperature (°C)"},
    markers=True
)
st.plotly_chart(fig4, use_container_width=True)

# --- City comparison ---
st.subheader("🌍 City Comparison")
cities = st.multiselect(
    "Select cities:",
    options=pdf["city"].unique(),
    default=pdf["city"].unique()[:3]
)

if cities:
    filtered = pdf[pdf["city"].isin(cities)]
    fig5 = px.line(
        filtered,
        x="date",
        y="temp_max",
        color="city",
        title="Temperature Comparison",
        labels={"date": "Date", "temp_max": "Temperature (°C)"},
        markers=True
    )
    st.plotly_chart(fig5, use_container_width=True)

# --- Data table ---
st.subheader("📋 Raw Data")
st.dataframe(pdf, use_container_width=True)

# --- Summary statistics ---
st.subheader("📊 Summary Statistics")
st.markdown("""
- **Coldest City:** {} (-{}°C)
- **Warmest City:** {} ({}°C)
- **Rainiest Cities:** {}
""".format(
    pdf.loc[pdf["temp_min"].idxmin(), "city"],
    abs(pdf["temp_min"].min()),
    pdf.loc[pdf["temp_max"].idxmax(), "city"],
    pdf["temp_max"].max(),
    ", ".join(pdf.groupby("city")["precipitation"].sum().sort_values(ascending=False).head(2).index.tolist())
))

st.markdown("---")
st.caption("🌤️ WeatherSpark — weather analysis using PySpark, Streamlit and Plotly")