from fastapi import FastAPI
from pydantic import BaseModel,Field
from typing import Annotated,Optional,Literal

app= FastAPI()
class diabetes_prediction(BaseModel):
    Pregnancies: int 
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int

class heart_prediction(BaseModel):
    age:Annotated[int,Field(...,gt=0,description="age shoudl not be negative")]
    sex:int
    cp:int
    trestbps:int
    chol:int
    fbs:int
    restecg:int
    thalach:int
    exang:int
    oldpeak:float
    slope:int
    ca:int
    thal:int
class anemia_prediction(BaseModel):
    Gender:int
    Hemoglobin:float
    MCH:float
    MCHC:float
    MCV:float