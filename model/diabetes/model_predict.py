import pandas as pd
import joblib
from schema.user_input import diabetes_prediction

pipeline = joblib.load('model/diabetes/model_files/model_predict.pkl')

def predict_diabetes(data: diabetes_prediction):
    input_data = data.dict()

    columns_order = [
        "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
        "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"
    ]

    input_df = pd.DataFrame([[input_data[col] for col in columns_order]], columns=columns_order)

    # Predict
    pred = pipeline.predict(input_df)
    prob = pipeline.predict_proba(input_df)

    # ✅ Always return a dict with required keys
    return {
        "prediction": "Diabetes" if pred[0] == 1 else "No Diabetes",
        "probability_no_diabetes": float(prob[0][0]),
        "probability_diabetes": float(prob[0][1])
    }
