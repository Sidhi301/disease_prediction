import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Disease Prediction System",
    page_icon="🧑‍⚕️",
    layout="centered"
)

st.title("🧑‍⚕️ Disease Prediction System")
st.markdown("Predict **Diabetes**, **Heart Disease**, or **Anemia** using ML models")

BASE_URL = "http://127.0.0.1:8000"

# ---------------- Helper Function ----------------
def call_api(endpoint, payload):
    try:
        response = requests.post(f"{BASE_URL}{endpoint}", json=payload, timeout=10)

        if response.status_code != 200:
            try:
                error_data = response.json()
                return None, error_data["detail"][0]["msg"]
            except:
                return None, "Something went wrong"

        return response.json(), None

    except requests.exceptions.ConnectionError:
        return None, "Backend not running"
    except requests.exceptions.Timeout:
        return None, "Server timeout"
    except Exception as e:
        return None, str(e)

# ---------------- Disease Selector ----------------
disease = st.selectbox(
    "Select Disease",
    ["Diabetes", "Heart Disease", "Anemia"]
)

# ===================== DIABETES =====================
if disease == "Diabetes":
    st.subheader(" Diabetes Prediction")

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

        #  Validation
        if age < 12 and preg > 0:
            st.error(" Pregnancy not possible under age 12")

        else:
            payload = {
                "Pregnancies": int(preg),
                "Glucose": int(glucose),
                "BloodPressure": int(bp),
                "SkinThickness": int(skin),
                "Insulin": int(insulin),
                "BMI": float(bmi),
                "DiabetesPedigreeFunction": float(dpf),
                "Age": int(age)
            }

            res, error = call_api("/predict/diabetes", payload)

            if error:
                st.error(f" {error}")
            else:
                st.divider()
                st.subheader(" Prediction Result")

                if res.get("prediction") == "Diabetes":
                    st.error(" High Risk of Diabetes")
                else:
                    st.success(" Low Risk of Diabetes")

                st.metric("Diabetes Probability", f"{res.get('probability_diabetes',0)*100:.2f}%")
                st.metric("No Diabetes Probability", f"{res.get('probability_no_diabetes',0)*100:.2f}%")

                #  Explainability
                if "feature_impact" in res:
                    st.subheader(" Why this prediction?")

                    impact = res["feature_impact"]

                    impact_df = pd.DataFrame({
                        "Feature": list(impact.keys()),
                        "Impact": list(impact.values())
                    }).sort_values(by="Impact", key=abs, ascending=False)

                    st.bar_chart(impact_df.set_index("Feature"))

                    #  Top feature
                    top_feature = impact_df.iloc[0]
                    st.info(f" Most impactful feature: {top_feature['Feature']}")

                    #  Factors
                    st.subheader(" Key Factors")
                    top_factors = impact_df.head(3)

                    for _, row in top_factors.iterrows():
                        if row["Impact"] > 0:
                            st.write(f" {row['Feature']} increases risk")
                        else:
                            st.write(f" {row['Feature']} reduces risk")

                    st.info("These factors are contributing to an increased risk of diabetes.")
# ===================== HEART =====================
elif disease == "Heart Disease":
    st.subheader(" Heart Disease Prediction")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", min_value=1, max_value=120)
        sex = st.selectbox("Sex", ["Male", "Female"])
        cp = st.selectbox("Chest Pain Type",
                          ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"])
        trestbps = st.number_input("Resting Blood Pressure")
        chol = st.number_input("Cholesterol")

    with col2:
        thalach = st.number_input("Max Heart Rate")
        exang = st.selectbox("Exercise Angina", ["No", "Yes"])
        oldpeak = st.number_input("ST Depression")
        ca = st.selectbox("Major Vessels", [0, 1, 2, 3])
        thal = st.selectbox("Thalassemia", ["Normal", "Fixed Defect", "Reversible Defect"])

    if st.button("🔍 Predict Heart Disease"):
        payload = {
            "age": age,
            "sex": 1 if sex == "Male" else 0,
            "cp": ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"].index(cp),
            "trestbps": trestbps,
            "chol": chol,
            "fbs": 0,
            "restecg": 0,
            "thalach": thalach,
            "exang": 1 if exang == "Yes" else 0,
            "oldpeak": oldpeak,
            "slope": 1,
            "ca": ca,
            "thal": {"Normal": 1, "Fixed Defect": 2, "Reversible Defect": 3}[thal]
        }

        res, error = call_api("/predict/heart", payload)
        if error:
         st.error(f" {error}")
        else:
            st.divider()
            st.subheader(" Prediction Result")

            if res.get("prediction") == "Heart Disease":
                st.error("High Risk of Heart Disease")
            else:
                st.success(" Low Risk of Heart Disease")
            st.metric("Heart Disease Probability", f"{res.get('probability_heart',0)*100:.2f}%")
            st.metric("No Heart Disease Probability", f"{res.get('probability_no_heart',0)*100:.2f}%")

            #  Explainability
            if "feature_impact" in res:
                st.subheader(" Why this prediction?")

                impact = res["feature_impact"]

                impact_df = pd.DataFrame({
                    "Feature": list(impact.keys()),
                    "Impact": list(impact.values())
                }).sort_values(by="Impact", key=abs, ascending=False)

                st.bar_chart(impact_df.set_index("Feature"))

                #  feature
                top_feature = impact_df.iloc[0]
                st.info(f" Most impactful feature: {top_feature['Feature']}")

                #  Top 3 factors
                st.subheader("Key Factors")
                top_factors = impact_df.head(3)

                for _, row in top_factors.iterrows():
                    if row["Impact"] > 0:
                        st.write(f" {row['Feature']} increases risk")
                    else:
                        st.write(f" {row['Feature']} reduces risk")

                st.info("These factors are contributing to your heart disease risk.")


# ===================== ANEMIA =====================
elif disease == "Anemia":
    st.subheader(" Anemia Prediction")

    gender = st.selectbox("Gender", ["Male", "Female"])
    hemoglobin = st.number_input("Hemoglobin")
    mch = st.number_input("MCH")
    mchc = st.number_input("MCHC")
    mcv = st.number_input("MCV")

    if st.button("🔍 Predict Anemia"):
        payload = {
            "Gender": 0 if gender == "Male" else 1,
            "Hemoglobin": hemoglobin,
            "MCH": mch,
            "MCHC": mchc,
            "MCV": mcv
        }

        res, error = call_api("/predict/anemia", payload)

        if error:
            st.error(f" {error}")
        else:
            st.divider()
            st.subheader(" Prediction Result")

            if res.get("prediction") == "anemia":
                st.error(" Anemia Detected")
            else:
                st.success(" Normal")

            #  Explainability
            if "feature_impact" in res:
                st.subheader("Why this prediction?")

                impact = res["feature_impact"]

                impact_df = pd.DataFrame({
                    "Feature": list(impact.keys()),
                    "Impact": list(impact.values())
                }).sort_values(by="Impact", key=abs, ascending=False)

                st.bar_chart(impact_df.set_index("Feature"))

                #  Top feature
                top_feature = impact_df.iloc[0]
                st.info(f" Most impactful feature: {top_feature['Feature']}")

                #  Top 3 factors
                st.subheader(" Key Factors")
                top_factors = impact_df.head(3)

                for _, row in top_factors.iterrows():
                    if row["Impact"] > 0:
                        st.write(f" {row['Feature']} increases anemia risk")
                    else:
                        st.write(f"{row['Feature']} helps maintain normal levels")

                st.info("These factors influenced your anemia prediction.")