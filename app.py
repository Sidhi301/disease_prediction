import joblib
from fastapi import FastAPI
import pandas as pd 
import numpy as np
from sklearn.pipeline import Pipeline
from schema.user_input import userInput
from model.model_predict import predict_diabetes
from fastapi.responses import JSONResponse

#import the trained model and put it in the pipelines 
scalar= joblib.load("model/scaler.sav")
model= joblib.load("model/diabetes_model.sav")

# creating a pipelines 
pipeline= Pipeline([
    ('scaler', scalar),
    ('model', model)

])
joblib.dump(pipeline,'model/model_predict.pkl')



app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Diabetes Prediction API"}

@app.post("/predict")
def predict_endpoint(data: userInput):
    try:
        result = predict_diabetes(data)
        return result  # ✅ must be dict with 'prediction' key
    except Exception as e:
        # Catch backend errors to return JSON
        return {"error": str(e)}


    



