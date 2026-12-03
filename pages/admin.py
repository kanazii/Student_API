import streamlit as st
import pandas as pd
import requests

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="🛠️",
    layout="wide"
)

st.title("Student Management Dashboard")

try:
    response = requests.get(
        "http://127.0.0.1:8000/students",
        timeout=5
    )

    response.raise_for_status()

    df = pd.DataFrame(response.json())

    st.subheader("Overview")

    st.metric(
        label="Total Registered Students",
        value=len(df)
    )

    st.subheader("Registered Students")

    st.dataframe(df, use_container_width=True)

    st.subheader("Students per Course")

    if not df.empty:
        course_counts = df["course"].value_counts()
        st.bar_chart(course_counts)
    else:
        st.info("No students registered yet.")

except requests.exceptions.RequestException:
    st.error("Unable to connect to the backend server.")

except (KeyError, ValueError):
    st.error("Invalid student data received from the backend.")