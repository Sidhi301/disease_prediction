import pandas as pd 
import numpy as np
import joblib
from schema.user_input import anemia_prediction
from utils.pipeline_create import create_pipelines
create_pipelines('anemia')
pipeline=joblib.load("model/anemia/model_files/model_predict.pkl")

def predict_anemia(data:anemia_prediction):
    try:
        input_data = data.dict()
        #arrange the cols in the sequence
        colm=['Gender', 'Hemoglobin', 'MCH', 'MCHC', 'MCV']
        data_frame=pd.DataFrame([[input_data[cols]for cols in colm ]],columns=colm)

        pred = pipeline.predict(data_frame)
        proba = pipeline.predict_proba(data_frame)
        input_df = pd.DataFrame([[input_data[col] for col in colm]], columns=colm)

        feature_impact = {
            "Hemoglobin": 1 - (input_df["Hemoglobin"][0] / 15),
            "MCH": 1 - (input_df["MCH"][0] / 35),
            "MCHC": 1 - (input_df["MCHC"][0] / 36),
            "MCV": 1 - (input_df["MCV"][0] / 100)
        }

        return{
            'prediction':'anemia'if pred[0]==1 else 'no anemia',
            'probability_of_no_anemia':float(proba[0][0]),
            'probability_of_anemia': float(proba[0][1])
        }
    except Exception as e:
        return {
            "error": str(e),
            "error_type": type(e).__name__
        }


  
    