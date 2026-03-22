import pandas as pd 
from schema.user_input import heart_prediction


import joblib


pipeline=joblib.load("model/heart/model_files/model_predict.pkl")
def predict_heart(data:heart_prediction):
    input_data=data.dict()
    cols_order=['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']
    #arrange the columns in the same sequence or same order 
    data_frame=pd.DataFrame([[input_data[cols] for cols in cols_order]],columns=cols_order)

    #predict the output
    pred=pipeline.predict(data_frame)
    prob=pipeline.predict_proba(data_frame)
    input_df = pd.DataFrame([[input_data[col] for col in cols_order]], columns=cols_order)

    feature_impact = {
        "Age": input_df["age"][0] / 100,
        "Cholesterol": input_df["chol"][0] / 300,
        "Max Heart Rate": input_df["thalach"][0] / 200,
        "Oldpeak (ST Depression)": input_df["oldpeak"][0] / 5,
        "Resting BP": input_df["trestbps"][0] / 200
}


    #return alway in the dict format 
    return {
    "prediction": "Heart Disease" if pred[0] == 0 else "No Heart Disease",
    "probability_heart": float(prob[0][0]),
    "probability_no_heart": float(prob[0][1]),
    "feature_impact":feature_impact
}




