from fastapi import APIRouter

from backend.schemas.health_schema import HealthInput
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
# Combined Health Prediction Endpoint
# ==========================================

@router.post("")
def health_prediction(user: HealthInput):

    user_data = user.model_dump()

    diabetes_input = {
        "pregnancies": 0,
        "glucose": user_data["glucose"],
        "bloodpressure": user_data["blood_pressure"],
        "skinthickness": 20.0,
        "insulin": 80.0,
        "bmi": user_data["bmi"],
        "diabetespedigreefunction": 0.47,
        "age": user_data["age"],
    }

    heart_input = {
        "age": user_data["age"],
        "resting_bp": user_data["blood_pressure"],
        "cholesterol": 200.0,
        "max_heart_rate": max(80.0, 220.0 - user_data["age"]),
        "oldpeak": 0.0,
        "sex_male": 1 if user_data["gender"] == "Male" else 0,
        "dataset_hungary": 0,
        "dataset_switzerland": 0,
        "dataset_va_long_beach": 0,
        "cp_atypical_angina": 0,
        "cp_non_anginal": 0,
        "cp_typical_angina": 0,
        "fbs_true": 0,
        "restecg_normal": 1,
        "restecg_st_t_abnormality": 0,
        "exang_true": 0,
        "slope_flat": 0,
        "slope_upsloping": 1,
    }

    diabetes_result = predict_diabetes(diabetes_input)
    heart_result = predict_heart(heart_input)

    recommendations = generate_recommendations(
        user_data=user_data,
        diabetes_probability=diabetes_result["risk_score"],
        heart_probability=heart_result["risk_score"],
    )

    confidence = (
        max(
            diabetes_result["risk_score"],
            1 - diabetes_result["risk_score"],
        )
        + max(
            heart_result["risk_score"],
            1 - heart_result["risk_score"],
        )
    ) / 2

    return {
        "diabetes_risk": diabetes_result["risk_score"],
        "heart_risk": heart_result["risk_score"],
        "diabetes_label": diabetes_result["risk_level"],
        "heart_label": heart_result["risk_level"],
        "confidence_score": round(confidence, 2),
        "recommendations": recommendations,
    }


# ==========================================
# Diabetes Endpoint
# ==========================================

@router.post("/diabetes")
def diabetes_prediction(user: DiabetesInput):

    user_data = user.model_dump()

    result = predict_diabetes(user_data)

    recommendations = generate_recommendations(
        user_data=user_data,
        diabetes_probability=result["risk_score"],
        heart_probability=0.0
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

    recommendations = generate_recommendations(
        user_data=user_data,
        diabetes_probability=0.0,
        heart_probability=result["risk_score"]
    )

    return {
        "disease": "Heart Disease",
        "result": result,
        "recommendations": recommendations
    }