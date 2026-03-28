import streamlit as st
import pickle
import numpy as np

# --- Page Config ---
st.set_page_config(
    page_title="Loan Eligibility Predictor",
    page_icon="🏦",
    layout="centered"
)

# --- Load Model ---
@st.cache_resource
def load_model():
    with open("model.pkl", "rb") as f:
        return pickle.load(f)

try:
    model = load_model()
    model_loaded = True
except FileNotFoundError:
    model_loaded = False

# --- Title ---
st.title("🏦 Loan Eligibility Predictor")
st.markdown("Fill in the details below to check loan approval eligibility.")
st.divider()

# --- Input Form ---
col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Gender", ["Male", "Female"])
    married = st.selectbox("Married", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
    education = st.selectbox("Education", ["Graduate", "Not Graduate"])
    self_employed = st.selectbox("Self Employed", ["No", "Yes"])
    property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

with col2:
    applicant_income = st.number_input("Applicant Income (₹)", min_value=0, value=5000, step=100)
    coapplicant_income = st.number_input("Co-applicant Income (₹)", min_value=0, value=0, step=100)
    loan_amount = st.number_input("Loan Amount (in thousands ₹)", min_value=1, value=100, step=1)
    loan_amount_term = st.selectbox("Loan Amount Term (months)", [12, 36, 60, 84, 120, 180, 240, 300, 360, 480])
    credit_history = st.selectbox("Credit History", [1, 0], format_func=lambda x: "Good (1)" if x == 1 else "Bad (0)")

st.divider()

# --- Encode Inputs ---
def encode_inputs():
    gender_enc = 1 if gender == "Male" else 0
    married_enc = 1 if married == "Yes" else 0
    dependents_enc = 3 if dependents == "3+" else int(dependents)
    education_enc = 0 if education == "Graduate" else 1
    self_employed_enc = 1 if self_employed == "Yes" else 0
    property_area_enc = {"Urban": 2, "Semiurban": 1, "Rural": 0}[property_area]

    features = np.array([[
        gender_enc,
        married_enc,
        dependents_enc,
        education_enc,
        self_employed_enc,
        applicant_income,
        coapplicant_income,
        loan_amount,
        loan_amount_term,
        credit_history,
        property_area_enc
    ]])
    return features

# --- Predict Button ---
if st.button("🔍 Check Eligibility", use_container_width=True, type="primary"):
    if not model_loaded:
        st.error("⚠️ model.pkl not found. Please place your trained model file in the same directory as app.py.")
    else:
        features = encode_inputs()
        prediction = model.predict(features)[0]

        st.divider()
        if prediction == 1 or prediction == "Y":
            st.success("✅ **Loan Approved!**")
            st.markdown("Great news! Based on the provided details, this application is **eligible** for a loan.")
        else:
            st.error("❌ **Loan Not Approved**")
            st.markdown("Based on the provided details, this application does **not qualify** for a loan at this time.")

        # Show input summary
        with st.expander("📋 View Input Summary"):
            summary = {
                "Gender": gender,
                "Married": married,
                "Dependents": dependents,
                "Education": education,
                "Self Employed": self_employed,
                "Applicant Income": f"₹{applicant_income:,}",
                "Co-applicant Income": f"₹{coapplicant_income:,}",
                "Loan Amount": f"₹{loan_amount * 1000:,}",
                "Loan Term": f"{loan_amount_term} months",
                "Credit History": "Good" if credit_history == 1 else "Bad",
                "Property Area": property_area,
            }
            for k, v in summary.items():
                st.write(f"**{k}:** {v}")

# --- Footer ---
st.divider()
st.caption("Model: Support Vector Classifier (SVC) | Dataset: Loan Prediction Dataset")
