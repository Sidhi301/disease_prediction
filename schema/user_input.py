from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()
class userInput(BaseModel):
    Pregnancies: int 
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int
