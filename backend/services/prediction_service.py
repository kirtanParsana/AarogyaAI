from config.paths import MODEL_DIR
import pandas as pd
from backend.services.model_registry import (
    get_diabetes_model,
    get_heart_model,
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

    model = get_diabetes_model()

    prediction = model.predict(df)[0]

    probability = (
       model.predict_proba(df)[0][1]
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

    model = get_heart_model()

    prediction = model.predict(df)[0]

    probability = (
        model.predict_proba(df)[0][1]
    )

    return {
        "prediction": int(prediction),
        "risk_score": round(float(probability), 2),
        "risk_level": risk_level(probability)
    }