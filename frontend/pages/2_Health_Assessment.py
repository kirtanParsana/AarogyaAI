from typing import Any

import streamlit as st

from services.api import APIError, get_prediction
from utils.ui import configure_page, render_page_header, render_sidebar, section_heading


configure_page("Health Assessment")
render_sidebar("Assessment")
render_page_header(
    "Health Assessment",
    "Share a few health and lifestyle details for your personalized risk analysis.",
    "02",
)


def validate_inputs(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if data["height"] <= 0 or data["weight"] <= 0:
        errors.append("Height and weight must be greater than zero.")
    if not 10 <= data["age"] <= 100:
        errors.append("Age must be between 10 and 100 years.")
    if not 40 <= data["glucose"] <= 500:
        errors.append("Glucose must be between 40 and 500 mg/dL.")
    if not 60 <= data["blood_pressure"] <= 250:
        errors.append("Systolic blood pressure must be between 60 and 250 mmHg.")
    if not 0 <= data["sleep"] <= 16:
        errors.append("Sleep duration must be between 0 and 16 hours.")
    return errors


# Step 1: Personal Information
section_heading(
    "Step 1: Personal Information",
    "Who you are",
    "We'll use these details to personalize your analysis.",
)
personal_1, personal_2 = st.columns(2, gap="medium")
with personal_1:
    age = st.number_input(
        "Age (years)", min_value=10, max_value=100, value=35,
        help="Your age at the time of this assessment.",
    )
    height = st.number_input(
        "Height (cm)", min_value=100.0, max_value=230.0, value=170.0, step=0.5,
        help="Used with weight to calculate your BMI.",
    )
with personal_2:
    gender = st.selectbox(
        "Gender", ["Female", "Male", "Other"],
        help="Used only where a clinical model includes sex as a risk factor.",
    )
    weight = st.number_input(
        "Weight (kg)", min_value=25.0, max_value=250.0, value=72.0, step=0.5,
        help="Use your current weight for the most relevant estimate.",
    )

bmi = round(weight / ((height / 100) ** 2), 1)
st.markdown(
    f'<div class="bmi-strip"><span>Calculated BMI</span><strong>{bmi}</strong>'
    '<small>Updated automatically from height and weight</small></div>',
    unsafe_allow_html=True,
)

# Step 2: Health Metrics
section_heading(
    "Step 2: Health Metrics",
    "Key measurements",
    "Use recent values for the most accurate estimate.",
)
health_1, health_2 = st.columns(2, gap="medium")
with health_1:
    glucose = st.number_input(
        "Fasting glucose (mg/dL)", min_value=40.0, max_value=500.0,
        value=100.0, step=1.0,
        help="A recent fasting blood glucose reading is preferred.",
    )
with health_2:
    blood_pressure = st.number_input(
        "Systolic blood pressure (mmHg)", min_value=60.0, max_value=250.0,
        value=120.0, step=1.0,
        help="Enter the upper number from a blood pressure reading.",
    )

# Step 3: Lifestyle Information
section_heading(
    "Step 3: Lifestyle Information",
    "Daily habits",
    "These factors play a key role in long-term health.",
)
life_1, life_2 = st.columns(2, gap="medium")
with life_1:
    sleep = st.slider(
        "Average sleep duration", 0.0, 16.0, 7.0, 0.5,
        help="Typical hours of sleep per night.",
    )
    smoking = st.selectbox(
        "Smoking status", ["Never", "Former smoker", "Current smoker"],
        help="Include cigarettes and other smoked tobacco products.",
    )
with life_2:
    activity_label = st.select_slider(
        "Physical activity (days/week)",
        options=list(range(8)),
        value=3,
        help="Days with at least 30 minutes of moderate activity.",
    )
    alcohol = st.selectbox(
        "Alcohol consumption", ["None", "Occasional", "Regular"],
        help="Occasional means up to a few servings per month.",
    )

# Step 4: Submit
section_heading(
    "Step 4: Review & Submit",
    "Ready to analyze",
    "When you're ready, submit to get your personalized results.",
)
submit_col1, submit_col2, submit_col3 = st.columns([1, 2, 1])
with submit_col2:
    submitted = st.button(
        "Analyze My Health", type="primary", use_container_width=True
    )

if submitted:
    user_inputs = {
        "age": int(age),
        "gender": gender,
        "height": float(height),
        "weight": float(weight),
        "bmi": bmi,
        "sleep": float(sleep),
        "physical_activity": int(activity_label),
        "smoking": 1 if smoking == "Current smoker" else 0,
        "smoking_status": smoking,
        "alcohol": 0 if alcohol == "None" else 1,
        "alcohol_status": alcohol,
        "glucose": float(glucose),
        "blood_pressure": float(blood_pressure),
    }
    errors = validate_inputs(user_inputs)
    if errors:
        for error in errors:
            st.error(error)
    else:
        try:
            with st.spinner("Analyzing your health profile..."):
                result = get_prediction(user_inputs)
            st.session_state["user_inputs"] = user_inputs
            st.session_state["prediction_results"] = result
            st.session_state["recommendations"] = result["recommendations"]
            st.switch_page("pages/3_Dashboard.py")
        except APIError as exc:
            st.error(str(exc))
            st.info(
                "Confirm the FastAPI server is running at the configured API URL, "
                "then submit the assessment again."
            )

st.markdown(
    '<div class="privacy-note">Your entries are used only to request this assessment. '
    "Avoid entering identifying information.</div>",
    unsafe_allow_html=True,
)
