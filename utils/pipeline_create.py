import joblib
from sklearn.pipeline import Pipeline

def create_pipelines(disease_name):
    scaler_path = joblib.load(f"model/{disease_name}/model_files/scaler.sav")
    model_path=joblib.load(f"model/{disease_name}/model_files/{disease_name}.sav")
    pipeline_path=f"model/{disease_name}/model_files/model_predict.pkl"
    
    #loading  the scaler and model file 
    pipeline=Pipeline([
        ('scaler',scaler_path),
        ('model',model_path)])
    
    joblib.dump(pipeline,pipeline_path)



    
#import the trained model and put it in the pipelines 
# scalar= joblib.load("model/diabetes/model_files/scaler.sav")
# model= joblib.load("model/diabetes/model_files//diabetes_model.sav")

# # creating a pipelines 
# pipeline= Pipeline([
#     ('scaler', scalar),
#     ('model', model)
# ])
# joblib.dump(pipeline,'model/diabetes/model_files/model_predict.pkl')