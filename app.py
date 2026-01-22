import joblib
from fastapi import FastAPI
import pandas as pd 
import numpy as np
from sklearn.pipeline import Pipeline
from schema.user_input import diabetes_prediction,heart_prediction,anemia_prediction
from model.diabetes.model_predict import predict_diabetes
from model.heart.model_predict import predict_heart
from model.anemia.model_predict import predict_anemia
from fastapi.responses import JSONResponse






app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Disease Prediction API"}

@app.post("/predict/diabetes")
def diabetes_api(data: diabetes_prediction):
    return predict_diabetes(data)

@app.post("/predict/heart")
def heart_api(data: heart_prediction):
    return predict_heart(data)
    
@app.post("/predict/anemia")
def anemia_api(data:anemia_prediction):
    return predict_anemia(data)


    



