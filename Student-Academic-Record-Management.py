
import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(
    page_title="Student Academic Records",
    page_icon="🎓",
    layout="wide"
)

FILE = "students.json"

def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

students = load_data()

st.title("🎓 Student Academic Record Management")
st.write("Manage student details and academic performance.")

st.divider()

menu = st.sidebar.selectbox(
    "Select Operation",
    ["Dashboard", "Add Student", "View Records",
     "Update Student", "Delete Student"]
)

if menu == "Dashboard":

    st.subheader("Academic Dashboard")

    col1, col2, col3 = st.columns(3)

    total = len(students)

    average = (
        sum(s["marks"] for s in students) / total
        if total > 0 else 0
    )

    passed = sum(1 for s in students if s["marks"] >= 40)

    col1.metric("Total Students", total)
    col2.metric("Average Marks", f"{average:.2f}")
    col3.metric("Passed Students", passed)

    if students:
        st.subheader("Recent Records")
        st.dataframe(pd.DataFrame(students), use_container_width=True)
    else:
        st.info("No student records available.")

elif menu == "Add Student":

    st.subheader("Add New Student")

    with st.form("add_form"):

        roll = st.text_input("Roll Number")
        name = st.text_input("Student Name")
        course = st.text_input("Course")
        semester = st.number_input("Semester", 1, 8)
        marks = st.number_input("Marks", 0, 100)

        submit = st.form_submit_button("Add Student")

        if submit:
            if not roll or not name or not course:
                st.error("Please fill all required fields.")

            elif any(s["roll"] == roll for s in students):
                st.error("Roll number already exists.")

            else:
                students.append({
                    "roll": roll,
                    "name": name,
                    "course": course,
                    "semester": semester,
                    "marks": marks
                })

                save_data(students)
                st.success("Student added successfully!")
                st.rerun()

elif menu == "View Records":

    st.subheader("All Student Records")

    if students:
        df = pd.DataFrame(students)

        search = st.text_input("Search by name or roll number")

        if search:
            df = df[
                df["name"].str.contains(search, case=False) |
                df["roll"].str.contains(search, case=False)
            ]

        st.dataframe(df, use_container_width=True)

    else:
        st.warning("No records found.")

elif menu == "Update Student":

    st.subheader("Update Student Record")

    if students:

        rolls = [s["roll"] for s in students]

        selected = st.selectbox("Select Roll Number", rolls)

        student = next(s for s in students if s["roll"] == selected)

        with st.form("update_form"):

            name = st.text_input("Name", student["name"])
            course = st.text_input("Course", student["course"])
            semester = st.number_input(
                "Semester", 1, 8, int(student["semester"])
            )
            marks = st.number_input(
                "Marks", 0, 100, int(student["marks"])
            )

            update = st.form_submit_button("Update Record")

            if update:
                student["name"] = name
                student["course"] = course
                student["semester"] = semester
                student["marks"] = marks

                save_data(students)
                st.success("Record updated successfully!")
                st.rerun()

    else:
        st.info("No students available to update.")

elif menu == "Delete Student":

    st.subheader("Delete Student Record")

    if students:

        rolls = [s["roll"] for s in students]

        selected = st.selectbox("Select Roll Number", rolls)

        student = next(s for s in students if s["roll"] == selected)

        st.write("Student Name:", student["name"])

        if st.button("Delete Student", type="primary"):
            students = [
                s for s in students if s["roll"] != selected
            ]

            save_data(students)
            st.success("Student deleted successfully!")
            st.rerun()

    else:
        st.info("No student records available.")
