import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 View Sleep Data")

try:
    df = pd.read_csv("Sleep.csv")
except FileNotFoundError:
    st.warning("No data found. Please add a sleep entry first.")
    st.stop()

selected_gender = st.selectbox("Filter by Gender", options=["All"] + sorted(df["Gender"].unique()))

if selected_gender != "All":
    df = df[df["Gender"] == selected_gender]

st.subheader(f"Showing Data for: {selected_gender}")
st.dataframe(df)

if not df.empty:
    df["Date"] = pd.to_datetime(df["Date"], errors='coerce')

    st.header("📈 Average Sleep Hours")
    st.metric(label="Average Sleep Hours", value=round(df["Hours"].mean(), 2))

    st.header("📅 Sleep Quality Over Time")
    st.line_chart(df.set_index("Date")[["Quality"]])

    st.header("🧁 Mood Distribution (Pie Chart)")
    mood_counts = df["Mood"].value_counts()
    fig_pie = px.pie(names=mood_counts.index, values=mood_counts.values,
                     title="Mood After Waking", color_discrete_sequence=px.colors.qualitative.Set3)
    st.plotly_chart(fig_pie, use_container_width=True)

    st.header("📊 Average Sleep Hours by Gender (Bar Chart)")
    gender_avg = df.groupby("Gender")["Hours"].mean().reset_index()
    fig_bar = px.bar(gender_avg, x="Gender", y="Hours", color="Gender",
                     title="Average Sleep by Gender", text_auto=".2f")
    st.plotly_chart(fig_bar, use_container_width=True)
else:
    st.warning("No data available for the selected gender.")
