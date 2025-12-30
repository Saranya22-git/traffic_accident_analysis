import streamlit as st
import pandas as pd
import plotly.express as px


from data_loader import *
from time_analysis import *
from condition_analysis import *
from cause_analysis import *
from injury_analysis import *

st.set_page_config(page_title="Traffic Accident Analytics", layout="wide")

st.title("🚦 Traffic Accident Analytics Dashboard")
st.write("Clean, optimized decision-support system using data analytics.")

# Load and preprocess
df = load_data("data/traffic_accidents.csv")
df = filter_recent_data(df, years=2)
df = add_risk_score(df)
df = classify_risk(df)
df = add_intensity_score(df)

# ---------------- Sidebar Controls ----------------
st.sidebar.header("🔍 Data Control")

sample_size = st.sidebar.slider(
    "Records to visualize",
    min_value=1000,
    max_value=min(20000, len(df)),
    value=min(5000, len(df)),
    step=1000
)
df = df.sample(sample_size, random_state=42)

# ---------------- KPIs ----------------
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Accidents", len(df))
c2.metric("Fatal Injuries", int(df['injuries_fatal'].sum()))
c3.metric("High Risk Accidents", int((df['risk_level'] == 'High Risk').sum()))
c4.metric("Avg Risk Score", round(df['risk_score'].mean(), 2))
c5.metric("Avg Intensity Score", round(df['intensity_score'].mean(), 2))

# ---------------- Time Analysis ----------------
st.subheader("⏰ Time-Based Analysis")
st.plotly_chart(accidents_by_hour(df), use_container_width=True)
st.plotly_chart(day_night_analysis(df), use_container_width=True)
st.plotly_chart(top_dangerous_hours(df), use_container_width=True)

# ---------------- Conditions ----------------
st.subheader("🌦 Condition Analysis")
st.plotly_chart(weather_analysis(df), use_container_width=True)
st.plotly_chart(lighting_analysis(df), use_container_width=True)
st.plotly_chart(dangerous_combinations(df), use_container_width=True)

# ---------------- Causes ----------------
st.subheader("🚨 Cause Severity Analysis")
st.plotly_chart(cause_hotspots(df), use_container_width=True)
st.plotly_chart(cause_severity_rank(df), use_container_width=True)

# ---------------- Injuries ----------------
st.subheader("⚠ Injury Analytics")
st.plotly_chart(injury_distribution(df), use_container_width=True)
st.plotly_chart(severity_trend(df), use_container_width=True)

st.metric("🚑 Avg Injury Rate per Accident", injury_rate(df))

# ---------------- Smart Insights ----------------
st.subheader("🧠 Smart Insights")
st.success(f"""
• Peak accident hour: **{df['crash_hour'].value_counts().idxmax()}**
• Highest risk hour: **{df.groupby('crash_hour')['risk_score'].mean().idxmax()}**
• Most severe cause: **{df.groupby('prim_contributory_cause')['risk_score'].mean().idxmax()}**
""")

st.sidebar.download_button(
    "📥 Download Filtered Data",
    data=df.to_csv(index=False),
    file_name="filtered_accident_data.csv",
    mime="text/csv"
)
