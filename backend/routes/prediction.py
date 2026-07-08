from fastapi import APIRouter

from backend.schemas.request_schema import HealthInput
from backend.schemas.diabetes_schema import DiabetesInput
from backend.schemas.heart_schema import HeartInput

from backend.services.recommendation_service import generate_recommendations

from backend.services.prediction_service import (
    predict_diabetes,
    predict_heart
)

router = APIRouter(
    prefix="/predict",
    tags=["Prediction"]
)


# ==========================================
# Diabetes Endpoint
# ==========================================

@router.post("/diabetes")
def diabetes_prediction(user: DiabetesInput):

    user_data = user.model_dump()

    result = predict_diabetes(user_data)

    recommendations = (
        generate_recommendations(user_data)
    )

    return {
        "disease": "Diabetes",
        "result": result,
        "recommendations": recommendations
    }


# ==========================================
# Heart Endpoint
# ==========================================

@router.post("/heart")
def heart_prediction(user: HeartInput):

    user_data = user.model_dump()

    result = predict_heart(user_data)

    recommendations = (
        generate_recommendations(user_data)
    )

    return {
        "disease": "Heart Disease",
        "result": result,
        "recommendations": recommendations
    }