import streamlit as st
import pandas as pd
import re

from database import *
from ai_predict import get_health_prediction

create_table()

st.title("Health Prediction Application")

menu = ["Create","View","Update","Delete"]

choice = st.sidebar.selectbox("Menu",menu)


if choice == "Create":

    st.subheader("Add Patient")

    fullname = st.text_input("Full Name")
    dob = st.date_input("Date of Birth")
    email = st.text_input("Email")

    glucose = st.number_input("Glucose")
    haemoglobin = st.number_input("Haemoglobin")
    cholesterol = st.number_input("Cholesterol")

    if st.button("Predict and Save"):

        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(email_pattern,email):
            st.error("Invalid Email")

        else:

            remarks = get_health_prediction(
                glucose,
                haemoglobin,
                cholesterol
            )

            insert_data(
                fullname,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            )

            st.success("Record Saved")

            st.write("AI Prediction:")
            st.info(remarks)


elif choice == "View":

    st.subheader("Patient Records")

    data = view_all()

    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Full Name",
            "DOB",
            "Email",
            "Glucose",
            "Haemoglobin",
            "Cholesterol",
            "Remarks"
        ]
    )

    st.dataframe(df)


elif choice == "Update":

    st.subheader("Update Record")

    id = st.number_input("Patient ID",step=1)

    fullname = st.text_input("Full Name")
    dob = st.date_input("DOB")
    email = st.text_input("Email")

    glucose = st.number_input("Glucose")
    haemoglobin = st.number_input("Haemoglobin")
    cholesterol = st.number_input("Cholesterol")

    if st.button("Update"):

        remarks = get_health_prediction(
            glucose,
            haemoglobin,
            cholesterol
        )

        update_data(
            id,
            fullname,
            str(dob),
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )

        st.success("Updated Successfully")

elif choice == "Delete":

    st.subheader("Delete Record")

    id = st.number_input("Enter Patient ID",step=1)

    if st.button("Delete"):

        delete_data(id)

        st.success("Deleted Successfully")