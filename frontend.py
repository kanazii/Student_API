import streamlit as st
import requests

st.set_page_config(
    page_title="Student Registration",
    page_icon="🎓"
)

st.title("🎓 Student Management System")
st.subheader("Register a New Student")
             
with st.form("student_registration"):

    name = st.text_input("Student Name")

    course = st.selectbox(
        "Select Course",
        [
            "Computer Science",
            "Information Technology",
            "Data Science",
            "Software Engineering"
        ]
    )

    submit = st.form_submit_button("Register Student")

    if submit:

        if not name.strip():
            st.error("Please enter the student's name.")

        else:
            student_data = {
                "name": name,
                "course": course
            }

            try:
                response = requests.post(
                    "http://127.0.0.1:8000/students",
                    json=student_data
                )

                if response.status_code == 200:
                    st.success("Student registered successfully!")
                    st.json(response.json())

                else:
                    st.error(f"Registration failed: {response.text}")

            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to the FastAPI server.")