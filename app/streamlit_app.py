import streamlit as st
import joblib
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Churn App", layout="centered")

st.title("Customer Churn Prediction App")
st.write("This app predicts whether a customer is likely to churn.")

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "final_churn_model.joblib"
model = joblib.load(MODEL_PATH)

st.success("Model loaded successfully!")

st.header("Enter Customer Information")

gender = st.selectbox("Gender", ["Male", "Female"])
senior_citizen = st.selectbox("Senior Citizen", ["Yes", "No"])
partner = st.selectbox("Partner", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["Yes", "No"])

tenure_months = st.number_input("Tenure Months", min_value=0, max_value=100, value=12)

phone_service = st.selectbox("Phone Service", ["Yes", "No"])
multiple_lines = st.selectbox("Multiple Lines", ["Yes", "No", "No phone service"])

internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
online_security = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
online_backup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])
device_protection = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
tech_support = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
streaming_tv = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
streaming_movies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])

contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])
payment_method = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

monthly_charges = st.number_input("Monthly Charges", min_value=0.0, max_value=200.0, value=70.0)
total_charges = st.number_input("Total Charges", min_value=0.0, max_value=10000.0, value=1000.0)

if st.button("Predict Churn"):
    input_data = pd.DataFrame({
        "gender": [gender],
        "senior_citizen": [senior_citizen],
        "partner": [partner],
        "dependents": [dependents],
        "tenure_months": [tenure_months],
        "phone_service": [phone_service],
        "multiple_lines": [multiple_lines],
        "internet_service": [internet_service],
        "online_security": [online_security],
        "online_backup": [online_backup],
        "device_protection": [device_protection],
        "tech_support": [tech_support],
        "streaming_tv": [streaming_tv],
        "streaming_movies": [streaming_movies],
        "contract": [contract],
        "paperless_billing": [paperless_billing],
        "payment_method": [payment_method],
        "monthly_charges": [monthly_charges],
        "total_charges": [total_charges]
    })

    st.subheader("Input Data")
    st.dataframe(input_data)

    prediction = model.predict(input_data)[0]
    prediction_proba = model.predict_proba(input_data)[0][1]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("This customer is likely to churn.")
    else:
        st.success("This customer is not likely to churn.")

    st.write(f"Churn Probability: {prediction_proba:.2%}")