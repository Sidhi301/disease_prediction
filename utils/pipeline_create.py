import joblib
from sklearn.pipeline import Pipeline
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def create_pipelines(disease_name):
    #this is used to create pipline for different disease models
    # by this we can acces the mdoel and scalar file
    model_dir = os.path.join(BASE_DIR, "model", disease_name, "model_files")
    pipeline_path = os.path.join(model_dir, "model_predict.pkl")

    os.makedirs(model_dir, exist_ok=True)#creates directory if not exist

    if os.path.exists(pipeline_path):
        print(f"✔ Pipeline already exists for {disease_name}")
        return pipeline_path

    scaler_path = os.path.join(model_dir, "scaler.sav")
    model_path  = os.path.join(model_dir, f"{disease_name}.sav")

    # Check files exist
    if not os.path.exists(scaler_path):
        raise FileNotFoundError(f"Scaler file not found: {scaler_path}")
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found: {model_path}")

    print("Loading scaler:", scaler_path)
    print("Loading model :", model_path)

    scaler = joblib.load(scaler_path)
    model = joblib.load(model_path)

    pipeline = Pipeline([
        ("scaler", scaler),
        ("model", model)
    ])

    joblib.dump(pipeline, pipeline_path)
    print(f"✅ Pipeline created for {disease_name}")

    return pipeline_path




    
#import the trained model and put it in the pipelines 
# scalar= joblib.load("model/diabetes/model_files/scaler.sav")
# model= joblib.load("model/diabetes/model_files//diabetes_model.sav")

# # creating a pipelines 
# pipeline= Pipeline([
#     ('scaler', scalar),
#     ('model', model)
# ])
# joblib.dump(pipeline,'model/diabetes/model_files/model_predict.pkl')