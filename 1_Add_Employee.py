import streamlit as st
from employee import Employee

obj = Employee()

st.title("➕ Add Employee")

name = st.text_input("Employee Name")

gender = st.selectbox("Gender", ["Male", "Female", "Other"])

age = st.number_input("Age", min_value=18, max_value=65)

phone = st.text_input("Phone")

email = st.text_input("Email")

department = st.text_input("Department")

designation = st.text_input("Designation")

joining_date = st.date_input("Joining Date")

basic_salary = st.number_input("Basic Salary", min_value=0)

if st.button("Add Employee"):

    obj.add_employee(
        name,
        gender,
        age,
        phone,
        email,
        department,
        designation,
        joining_date,
        basic_salary
    )

    st.success("Employee Added Successfully")