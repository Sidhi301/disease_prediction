import streamlit as st
import requests

st.set_page_config(
    page_title="Disease Prediction System",
    page_icon="🧑‍⚕️",
    layout="centered"
)

st.title("🧑‍⚕️ Disease Prediction System")
st.markdown("Predict **Diabetes** or **Heart Disease** using ML models")

# ---------------- Disease Selector ----------------
disease = st.selectbox(
    "Select Disease",
    ["Diabetes", "Heart Disease","anemia"]
)

# ===================== DIABETES =====================
if disease == "Diabetes":
    st.subheader("🩸 Diabetes Prediction")

    col1, col2 = st.columns(2)

    with col1:
        preg = st.number_input("Pregnancies", min_value=0)
        glucose = st.number_input("Glucose Level")
        bp = st.number_input("Blood Pressure")
        skin = st.number_input("Skin Thickness")

    with col2:
        insulin = st.number_input("Insulin Level")
        bmi = st.number_input("BMI")
        dpf = st.number_input("Diabetes Pedigree Function")
        age = st.number_input("Age", min_value=1, max_value=120)

    if st.button("🔍 Predict Diabetes"):
        payload = {
            "Pregnancies": preg,
            "Glucose": glucose,
            "BloodPressure": bp,
            "SkinThickness": skin,
            "Insulin": insulin,
            "BMI": bmi,
            "DiabetesPedigreeFunction": dpf,
            "Age": age
        }

        with st.spinner("Predicting..."):
            try:
                res = requests.post(
                    "http://127.0.0.1:8000/predict/diabetes",
                    json=payload
                ).json()

                st.divider()
                st.subheader("📊 Prediction Result")

                if res["prediction"] == "Diabetes":
                    st.error("⚠️ High Risk of Diabetes")
                else:
                    st.success("✅ Low Risk of Diabetes")

                st.metric(
                    label="Diabetes Probability",
                    value=f"{res['probability_diabetes']*100:.2f}%"
                )

                st.metric(
                    label="No Diabetes Probability",
                    value=f"{res['probability_no_diabetes']*100:.2f}%"
                )

            except Exception as e:
                st.error(f"Backend Error: {e}")

# ===================== HEART =====================
elif disease == "Heart Disease":
    st.subheader("❤️ Heart Disease Prediction")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", min_value=1, max_value=120)
        sex = st.selectbox("Sex", ["Male", "Female"])
        cp = st.selectbox(
            "Chest Pain Type",
            ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"]
        )
        trestbps = st.number_input("Resting Blood Pressure")
        chol = st.number_input("Cholesterol")
        fbs = st.selectbox("Fasting Blood Sugar > 120", ["No", "Yes"])
        restecg = st.selectbox(
            "Resting ECG",
            ["Normal", "ST-T Abnormality", "Left Ventricular Hypertrophy"]
        )

    with col2:
        thalach = st.number_input("Maximum Heart Rate Achieved")
        exang = st.selectbox("Exercise Induced Angina", ["No", "Yes"])
        oldpeak = st.number_input("ST Depression")
        slope = st.selectbox(
            "Slope of ST Segment",
            ["Upsloping", "Flat", "Downsloping"]
        )
        ca = st.selectbox("Number of Major Vessels (0–3)", [0, 1, 2, 3])
        thal = st.selectbox(
            "Thalassemia",
            ["Normal", "Fixed Defect", "Reversible Defect"]
        )

    # 🔁 Encoding (MUST MATCH TRAINING)
    payload = {
        "age": age,
        "sex": 1 if sex == "Male" else 0,
        "cp": {
            "Typical Angina": 0,
            "Atypical Angina": 1,
            "Non-anginal Pain": 2,
            "Asymptomatic": 3
        }[cp],
        "trestbps": trestbps,
        "chol": chol,
        "fbs": 1 if fbs == "Yes" else 0,
        "restecg": {
            "Normal": 0,
            "ST-T Abnormality": 1,
            "Left Ventricular Hypertrophy": 2
        }[restecg],
        "thalach": thalach,
        "exang": 1 if exang == "Yes" else 0,
        "oldpeak": oldpeak,
        "slope": {
            "Upsloping": 0,
            "Flat": 1,
            "Downsloping": 2
        }[slope],
        "ca": ca,
        "thal": {
            "Normal": 1,
            "Fixed Defect": 2,
            "Reversible Defect": 3
        }[thal]
    }

    if st.button("🔍 Predict Heart Disease"):
        with st.spinner("Predicting..."):
            try:
                res = requests.post(
                    "http://127.0.0.1:8000/predict/heart",
                    json=payload
                ).json()

                st.divider()
                st.subheader("📊 Prediction Result")

                if res["prediction"] == "Heart Disease":
                    st.error("⚠️ High Risk of Heart Disease")
                else:
                    st.success("✅ Low Risk of Heart Disease")

                col1, col2 = st.columns(2)
                col1.metric(
                    "Heart Disease Probability",
                    f"{res['probability_heart']*100:.2f}%"
                )
                col2.metric(
                    "No Heart Disease Probability",
                    f"{res['probability_no_heart']*100:.2f}%"
                )

            except Exception as e:
                st.error(f"Backend Error: {e}")
    # =========================== anemia==================================
# ===================== ANEMIA =====================
elif disease == "anemia":
    st.subheader("🩸 Anemia Prediction")
    st.text("Enter Patient Details:")

    col1, col2, col3 = st.columns(3)
    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"])
    with col2:
        hemoglobin = st.number_input("Hemoglobin (g/dL)")
        mch = st.number_input("MCH (pg)")
    with col3:
        mchc = st.number_input("MCHC (g/dL)")
        mcv = st.number_input("MCV (fL)")

    if st.button("🔍 Predict Anemia"):
        payload = {
            "Gender": 0 if gender == "Male" else 1,
            "Hemoglobin": hemoglobin,
            "MCH": mch,
            "MCHC": mchc,
            "MCV": mcv
        }

        with st.spinner("Predicting..."):
            try:
                res = requests.post(
                    "http://127.0.0.1:8000/predict/anemia",
                    json=payload
                ).json()

                st.divider()
                st.subheader("📊 Prediction Result")

                if res["prediction"] == "anemia":
                    st.error("⚠️ Patient  have Anemia")
                else:
                    st.success("✅ Patient is Normal")

                # show probabilities if available
                if "probability_of_anemia" in res and "probability_of_no_anemia" in res:
                    col1, col2 = st.columns(2)
                    col1.metric(
                        "Anemia Probability",
                        f"{res['probability_of_anemia']*100:.2f}%"
                    )
                    col2.metric(
                        "No Anemia Probability",
                        f"{res['probability_of_no_anemia']*100:.2f}%"
                    )

            except Exception as e:
                st.error(f"Backend Error: {e}")

        

                

        
