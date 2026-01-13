# AI Coding Agent Instructions for FastAPI ML Disease Prediction Project

## Architecture Overview
This is a FastAPI-based ML prediction service with Streamlit frontend for disease prediction (diabetes, heart). Key components:
- **Backend**: FastAPI app in `app.py` with prediction endpoints
- **Models**: Pre-trained scikit-learn models stored as `.sav` files in `model/{disease}/model_files/`
- **Schemas**: Pydantic models in `schema/user_input.py` for input validation
- **Frontend**: Streamlit app in `frontend/diabetes.py` for diabetes prediction UI
- **Pipelines**: Dynamic pipeline creation combining scaler and model for predictions

## Critical Workflows
- **Run API**: `uvicorn app:app --reload` from project root
- **Run Frontend**: `streamlit run frontend/diabetes.py`
- **Model Loading**: Use `joblib.load()` for `.sav` files; pipelines created in `app.py` startup
- **Prediction Flow**: Input → Pydantic validation → DataFrame conversion → Pipeline predict → JSON response

## Project Conventions
- **Model Structure**: Each disease has `model/{disease}/model_predict.py` with `predict_{disease}()` function
- **Input Schema**: Classes like `diabetes_prediction` in `schema/user_input.py` with field annotations
- **Response Format**: Always return dict with `"prediction"`, `"probability_*"` keys (see `model/diabetes/model_predict.py`)
- **Data Handling**: Convert Pydantic models to DataFrames with specific column order before prediction
- **Error Handling**: Wrap predictions in try/except, return `{"error": str(e)}` for failures

## Key Patterns
- **Pipeline Usage**: Load scaler and model separately, combine in sklearn Pipeline, save as `.pkl`
- **Column Ordering**: Maintain exact column order matching training data (see diabetes example)
- **API Endpoints**: `/predict/{disease}` accepts disease-specific Pydantic model
- **Model Files**: `scaler.sav`, `{disease}_model.sav` in `model/{disease}/model_files/`

## Incomplete/In Progress
- Heart disease prediction endpoint exists but `predict_heart()` function is not implemented
- Heart prediction schema defined but model loading/pipeline not set up

## Dependencies
- FastAPI for API, scikit-learn for ML, Streamlit for UI
- Use virtual environment (`myenv/`) activated before running

## File References
- Core logic: `app.py`, `model/diabetes/model_predict.py`
- Input validation: `schema/user_input.py`
- Frontend: `frontend/diabetes.py`