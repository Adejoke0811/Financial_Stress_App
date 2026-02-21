import streamlit as st
import requests
import json
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# ------------------------------
# Azure ML Endpoint Configuration
# ------------------------------

url = os.getenv("AZURE_ENDPOINT")
api_key = os.getenv("AZURE_API_KEY")

if not api_key:
    st.error("API key not found. Please check your .env file.")
    st.stop()

if not url:
    st.error("Endpoint URL not found. Please check your .env file.")
    st.stop()

# ------------------------------
# Streamlit UI
# ------------------------------

st.set_page_config(page_title="Financial Stress Predictor", layout="centered")

st.title("💰 Financial Stress Prediction App")
st.write("Enter your financial information below to predict your financial stress level.")

# User Inputs
age = st.number_input("Age", min_value=18, max_value=100, step=1)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

employment_status = st.selectbox(
    "Employment Status",
    ["Employed", "Unemployed", "Self-Employed"]
)

monthly_income = st.number_input("Monthly Income (USD)", min_value=0.0, step=100.0)
monthly_expenses = st.number_input("Monthly Expenses (USD)", min_value=0.0, step=100.0)
savings = st.number_input("Savings (USD)", min_value=0.0, step=100.0)
loan_amount = st.number_input("Loan Amount (USD)", min_value=0.0, step=100.0)

# ------------------------------
# Prediction Button
# ------------------------------

if st.button("Predict Financial Stress"):

    # Format request exactly as Azure expects
    data = {
        "input_data": {
            "columns": [
                "age",
                "gender",
                "employment_status",
                "monthly_income_usd",
                "monthly_expenses_usd",
                "savings_usd",
                "loan_amount_usd"
            ],
            "data": [[
                age,
                gender,
                employment_status,
                monthly_income,
                monthly_expenses,
                savings,
                loan_amount
            ]]
        },
        "params": {}
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": f"Bearer {api_key}"
    }

    try:
        response = requests.post(url, headers=headers, json=data)

        if response.status_code == 200:
            result = response.json()

            st.success("Prediction Successful!")

            # Display raw result
            st.subheader("Model Output")
            st.json(result)

            # OPTIONAL: If model returns 0 or 1
            try:
                prediction = result[0]

                if prediction == 1:
                    st.error("⚠ High Financial Stress")
                else:
                    st.success("✅ Low Financial Stress")

            except:
                pass

        else:
            st.error(f"Request failed with status code: {response.status_code}")
            st.write(response.text)

    except Exception as e:
        st.error("An error occurred while calling the endpoint.")
        st.write(str(e))