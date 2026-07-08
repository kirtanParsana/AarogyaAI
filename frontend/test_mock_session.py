
import streamlit as st
import sys
from pathlib import Path

# Add frontend directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Mock session data
mock_user_inputs = {
    "age": 35,
    "gender": "Male",
    "height": 170.0,
    "weight": 72.0,
    "bmi": 24.9,
    "sleep": 7.0,
    "physical_activity": 3,
    "smoking": 0,
    "smoking_status": "Never",
    "alcohol": 0,
    "alcohol_status": "None",
    "glucose": 100.0,
    "blood_pressure": 120.0,
}

mock_prediction_results = {
    "diabetes_risk": 25.0,
    "heart_risk": 45.0,
    "diabetes_label": "Low Risk",
    "heart_label": "Moderate Risk",
    "confidence_score": 0.85,
    "diabetes_prediction": "Negative signal",
    "heart_prediction": "Negative signal",
    "recommendations": [
        {
            "category": "Diet",
            "title": "Favor high-fiber meals",
            "text": "Prioritize vegetables, whole grains, pulses, and minimally processed foods.",
            "priority": "Medium Priority",
            "reason": "Dietary fiber can support metabolic health and insulin sensitivity.",
        },
        {
            "category": "Exercise",
            "title": "Build a walking routine",
            "text": "Work toward 30 minutes of moderate movement on most days.",
            "priority": "Medium Priority",
            "reason": "Regular physical activity supports cardiovascular and metabolic resilience.",
        },
        {
            "category": "Sleep",
            "title": "Protect a seven-hour sleep window",
            "text": "Use a consistent bedtime and reduce bright screens before sleep.",
            "priority": "High Priority",
            "reason": "Adequate sleep is foundational for metabolic and cardiovascular health.",
        },
    ],
    "insights": [
        "The entered health markers are broadly favorable; maintain regular preventive screening.",
    ],
}

# Set mock session state
st.session_state["user_inputs"] = mock_user_inputs
st.session_state["prediction_results"] = mock_prediction_results
st.session_state["recommendations"] = mock_prediction_results["recommendations"]

print("✅ Mock session data initialized successfully!")
print(f"✅ User inputs: {mock_user_inputs}")
print(f"✅ Prediction results: {mock_prediction_results}")
print(f"✅ Recommendations: {mock_prediction_results['recommendations']}")
