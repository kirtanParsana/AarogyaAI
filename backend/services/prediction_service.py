import os
import joblib
import pandas as pd

# =====================================================
# Load Models
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

diabetes_model = joblib.load(
    os.path.join(BASE_DIR, "models", "diabetes_model.pkl")
)

heart_model = joblib.load(
    os.path.join(BASE_DIR, "models", "heart_model.pkl")
)


# =====================================================
# Risk Level Helper
# =====================================================

def risk_level(score):

    if score < 0.30:
        return "LOW"

    elif score < 0.70:
        return "MODERATE"

    return "HIGH"


# =====================================================
# Diabetes Prediction
# =====================================================

from backend.services.feature_engineering import (
    create_diabetes_features
)

def predict_diabetes(data):

    df = create_diabetes_features(data)

    prediction = diabetes_model.predict(df)[0]

    probability = (
        diabetes_model
        .predict_proba(df)[0][1]
    )

    return {
        "prediction": int(prediction),
        "risk_score": round(float(probability), 2),
        "risk_level": risk_level(probability)
    }


# =====================================================
# Heart Disease Prediction
# =====================================================

from backend.services.feature_engineering import (
    create_heart_features
)

def predict_heart(data):

    df = create_heart_features(data)

    prediction = heart_model.predict(df)[0]

    probability = (
        heart_model
        .predict_proba(df)[0][1]
    )

    return {
        "prediction": int(prediction),
        "risk_score": round(float(probability), 2),
        "risk_level": risk_level(probability)
    }