import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="WeatherSpark", page_icon="🌤️", layout="wide")

st.title("🌤️ WeatherSpark")
st.markdown("### Weather Analysis in Major Cities Around the World")
st.markdown("---")

# Читаем данные напрямую через Pandas
pdf = pd.read_csv("weather.csv")

# Преобразуем типы
pdf["temp_max"] = pdf["temp_max"].astype(float)
pdf["temp_min"] = pdf["temp_min"].astype(float)
pdf["precipitation"] = pdf["precipitation"].astype(float)

# График 1: Средняя температура
st.subheader("🌡️ Average Maximum Temperature by City")
avg_temp = pdf.groupby("city")["temp_max"].mean().reset_index()
fig1 = px.bar(avg_temp, x="city", y="temp_max", color="city", title="Average Temperature")
st.plotly_chart(fig1, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌧️ Precipitation by City")
    precip = pdf.groupby("city")["precipitation"].sum().reset_index()
    fig2 = px.pie(precip, values="precipitation", names="city", title="Precipitation Distribution")
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.subheader("❄️ Minimum Temperature")
    min_temp = pdf.groupby("city")["temp_min"].min().reset_index()
    fig3 = px.bar(min_temp, x="city", y="temp_min", color="city", title="Minimum Temperature")
    st.plotly_chart(fig3, use_container_width=True)

# Тренд по месяцам
st.subheader("📈 Temperature Trend by Month")
pdf["month"] = pd.to_datetime(pdf["date"]).dt.month
monthly = pdf.groupby("month")["temp_max"].mean().reset_index()
fig4 = px.line(monthly, x="month", y="temp_max", title="Average Temperature by Month", markers=True)
st.plotly_chart(fig4, use_container_width=True)

# Сравнение городов
st.subheader("🌍 City Comparison")
cities = st.multiselect("Select cities:", options=pdf["city"].unique(), default=pdf["city"].unique()[:3])
if cities:
    filtered = pdf[pdf["city"].isin(cities)]
    fig5 = px.line(filtered, x="date", y="temp_max", color="city", title="Temperature Comparison", markers=True)
    st.plotly_chart(fig5, use_container_width=True)

# Данные
st.subheader("📋 Raw Data")
st.dataframe(pdf, use_container_width=True)

# Статистика
st.subheader("📊 Summary Statistics")
st.markdown(f"""
- **Coldest City:** {pdf.loc[pdf['temp_min'].idxmin(), 'city']} ({pdf['temp_min'].min():.1f}°C)
- **Warmest City:** {pdf.loc[pdf['temp_max'].idxmax(), 'city']} ({pdf['temp_max'].max():.1f}°C)
""")

st.caption("🌤️ WeatherSpark — weather analysis using Streamlit and Plotly")
