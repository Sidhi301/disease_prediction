import streamlit as st
import requests

st.title("🧑‍⚕️ Diabetes Prediction System")
st.write("Enter patient details to predict diabetes risk")

# Input fields
preg = st.number_input("Pregnancies", min_value=0)
glucose = st.number_input("Glucose Level")
bp = st.number_input("Blood Pressure")
skin = st.number_input("Skin Thickness")
insulin = st.number_input("Insulin Level")
bmi = st.number_input("BMI")
dpf = st.number_input("Diabetes Pedigree Function")
age = st.number_input("Age", min_value=1, max_value=120)

if st.button("Predict"):
    user_input = {
        "Pregnancies": preg,
        "Glucose": glucose,
        "BloodPressure": bp,
        "SkinThickness": skin,
        "Insulin": insulin,
        "BMI": bmi,
        "DiabetesPedigreeFunction": dpf,
        "Age": age
    }
    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=user_input)
        result = response.json()

        st.subheader("Prediction Result")
        st.write(f"Prediction: {result['prediction']}")
        st.write(f"Probability of Diabetes: {result['probability_diabetes']*100:.2f}%")
        st.write(f"Probability of No Diabetes: {result['probability_no_diabetes']*100:.2f}%")

        if result['prediction'] == "Diabetes":
            st.error("⚠️ High risk of Diabetes")
        else:
            st.success("✅ Low risk of Diabetes")

    except Exception as e:
        st.error(f"Error connecting to backend: {e}")
