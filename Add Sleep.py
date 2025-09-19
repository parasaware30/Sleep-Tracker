import streamlit as st
import pandas as pd

st.title("➕ Add Sleep Data")

hours = st.slider("Sleep Hours", 0.0, 24.0, 7.0, 0.5)
mood = st.selectbox("Mood After Waking", ["😄 Happy", "😐 Okay", "😞 Tired"])
quality = st.slider("Sleep Quality (1-10)", 1, 10, 7)
gender = st.selectbox("Your Gender", ["Male", "Female"])
date = st.text_input("Date (e.g. 2025-07-28)")

if st.button("Add Entry"):
    new_data = pd.DataFrame([[date, hours, mood, quality, gender]],
                            columns=["Date", "Hours", "Mood", "Quality", "Gender"])
    try:
        old_data = pd.read_csv("sleep.csv")
        all_data = pd.concat([old_data, new_data], ignore_index=True)
    except:
        all_data = new_data

    all_data.to_csv("sleep.csv", index=False)
    st.success("Sleep entry added successfully!")
