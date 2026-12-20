
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

# Page settings
st.set_page_config(page_title="Bike-Sharing Demand Dashboard",layout="wide")

# Load data and model
@st.cache_data
def load_data(): return pd.read_csv("bikes_clean.csv", parse_dates=["date", "datetime"])

@st.cache_resource
def load_model(): return joblib.load("bike_demand_model_compressed.pkl")

bikes = load_data()
model = load_model()

# Dashboard title
st.title("Bike-Sharing Demand Dashboard")
st.write("Explore bike rental patterns and predict hourly demand.")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

years = st.sidebar.multiselect("Select Year", [2011, 2012], default=[2011, 2012])

seasons = st.sidebar.multiselect("Select Season", ["Winter", "Spring", "Summer", "Fall"], default=["Winter", "Spring", "Summer", "Fall"])

view = bikes[bikes["year"].isin(years) & bikes["season_name"].isin(seasons)]

if view.empty:
    st.warning("No data available for this selection.")
    st.stop()

# KPI cards
daily = view.groupby("date")["cnt"].sum()

st.subheader("Key Statistics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Rides", f"{view['cnt'].sum():,}")
c2.metric("Average Rides per Day", f"{daily.mean():,.0f}")
c3.metric("Casual Rider Share", f"{view['casual'].sum() / view['cnt'].sum():.1%}")
c4.metric("Busiest Hour",f"{view.groupby('hr')['cnt'].mean().idxmax()}:00")

# Charts
st.subheader("Demand Analysis")

left, right = st.columns(2)

hourly = view.groupby(["hr", "day_type"])["cnt"].mean().reset_index()

fig1 = px.line(hourly, x="hr", y="cnt", color="day_type", markers=True, title="Average Rides by Hour")

left.plotly_chart(fig1, width="stretch")

weather = view.groupby("weather")["cnt"].mean().reset_index()

fig2 = px.bar(weather, x="weather", y="cnt", title="Average Rides by Weather")

right.plotly_chart(fig2, width="stretch")

trend = daily.reset_index()

fig3 = px.line(trend, x="date", y="cnt", title="Daily Bike Rental Trend")

st.plotly_chart(fig3, width="stretch")

# Demand predictor
st.subheader("Predict Bike Rental Demand")
st.write("Choose conditions to estimate hourly bike rentals.")

a, b, c = st.columns(3)

hour = a.slider("Hour", 0, 23, 8)

working = b.radio("Day Type", ["Working day", "Weekend / holiday"]) == "Working day"

weather_choice = c.selectbox("Weather", ["Clear", "Mist / cloudy", "Light rain / snow"])

weather_code = {"Clear": 1, "Mist / cloudy": 2, "Light rain / snow": 3}[weather_choice]

temp = a.slider("Temperature (°C)", -5, 38, 20)
humidity = b.slider("Humidity (%)", 0, 100, 60)
month = c.slider("Month", 1, 12, 6)

season = {12: 1, 1: 1, 2: 1, 3: 2, 4: 2, 5: 2, 6: 3, 7: 3, 8: 3, 9: 4, 10: 4, 11: 4}[month]

# Prepare prediction input
row = pd.DataFrame([{"hr": hour, "workingday": int(working), "holiday": 0, "weekday": 3 if working else 0, "mnth": month, "season": season, "yr": 1, "weathersit": weather_code, "temp_c": temp, "feels_like_c": temp, "humidity_pct": humidity, "wind_speed": 10}])

prediction = int(model.predict(row)[0])

st.metric( "Predicted Rides in That Hour", f"{max(0, prediction):,}")

st.caption(
    "Note: Wind speed is fixed at 10, feels-like temperature equals "
    "actual temperature, and the model uses 2012 as the year."
)
