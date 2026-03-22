from pydantic import BaseModel, Field, model_validator
from typing import Annotated

class diabetes_prediction(BaseModel):
    Pregnancies: Annotated[int, Field(ge=0, le=20)]
    Glucose: Annotated[int, Field(ge=0, le=300)]
    BloodPressure: Annotated[int, Field(ge=0, le=200)]
    SkinThickness: Annotated[int, Field(ge=0, le=100)]
    Insulin: Annotated[int, Field(ge=0, le=900)]
    BMI: Annotated[float, Field(ge=0, le=70)]
    DiabetesPedigreeFunction: Annotated[float, Field(ge=0, le=3)]
    Age: Annotated[int, Field(ge=1, le=120)]

    @model_validator(mode='after')
    def check_pregnancy_logic(self):
       
        if self.Age < 12 and self.Pregnancies > 0:
            raise ValueError("Pregnancy not possible under age 12")
        return self

class heart_prediction(BaseModel):
    age: Annotated[int, Field(gt=0, lt=120)]
    sex: Annotated[int, Field(ge=0, le=1)]
    cp: Annotated[int, Field(ge=0, le=3)]
    trestbps: Annotated[int, Field(ge=80, le=200)]
    chol: Annotated[int, Field(ge=100, le=600)]
    fbs: Annotated[int, Field(ge=0, le=1)]
    restecg: Annotated[int, Field(ge=0, le=2)]
    thalach: Annotated[int, Field(ge=60, le=220)]
    exang: Annotated[int, Field(ge=0, le=1)]
    oldpeak: Annotated[float, Field(ge=0, le=10)]
    slope: Annotated[int, Field(ge=0, le=2)]
    ca: Annotated[int, Field(ge=0, le=4)]
    thal: Annotated[int, Field(ge=0, le=3)]
class anemia_prediction(BaseModel):
    Gender: Annotated[int, Field(ge=0, le=1)]
    Hemoglobin: Annotated[float, Field(ge=5, le=20)]
    MCH: Annotated[float, Field(ge=20, le=40)]
    MCHC: Annotated[float, Field(ge=30, le=38)]
    MCV: Annotated[float, Field(ge=70, le=120)]