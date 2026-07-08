from fastapi import APIRouter

from backend.schemas.health_schema import HealthInput

from backend.services.prediction_service import (
    predict_diabetes,
    predict_heart,
    diabetes_model,
    heart_model
)

from backend.services.recommendation_service import (
    generate_recommendations
)

router = APIRouter(
    prefix="/predict",
    tags=["Prediction"]
)

@router.post("/diabetes")
def diabetes_prediction(
    user: HealthInput
):

    user_data = user.dict()

    result = predict_diabetes(
        user_data,
        diabetes_model
    )

    recommendations = generate_recommendations(
        user_data
    )

    return {
        "disease": "Diabetes",
        "result": result,
        "recommendations": recommendations
    }

@router.post("/heart")
def heart_prediction(
    user: HealthInput
):

    user_data = user.dict()

    result = predict_heart(
        user_data,
        heart_model
    )

    recommendations = generate_recommendations(
        user_data
    )

    return {
        "disease": "Heart Disease",
        "result": result,
        "recommendations": recommendations
    }