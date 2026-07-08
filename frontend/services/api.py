import os
from typing import Any

import requests


API_BASE_URL = os.getenv("AAROGYAAI_API_URL", "http://localhost:8000").rstrip("/")
REQUEST_TIMEOUT = float(os.getenv("AAROGYAAI_API_TIMEOUT", "12"))


class APIError(RuntimeError):
    """A user-safe backend communication error."""


def _post(path: str, payload: dict[str, Any]) -> dict[str, Any]:
    try:
        response = requests.post(
            f"{API_BASE_URL}{path}",
            json=payload,
            timeout=REQUEST_TIMEOUT,
        )
    except requests.Timeout as exc:
        raise APIError(
            "The health analysis service took too long to respond. Please try again."
        ) from exc
    except requests.ConnectionError as exc:
        raise APIError(
            "The health analysis service is currently unavailable. "
            "Please check that the backend is running."
        ) from exc
    except requests.RequestException as exc:
        raise APIError("We could not securely complete the health analysis request.") from exc

    if response.status_code >= 400:
        detail = ""
        try:
            body = response.json()
            detail = body.get("detail", "") if isinstance(body, dict) else ""
        except ValueError:
            pass
        message = f" The server reported: {detail}" if detail else ""
        raise APIError(f"The health analysis service rejected the request.{message}")

    try:
        data = response.json()
    except ValueError as exc:
        raise APIError("The health analysis service returned an unreadable response.") from exc
    if not isinstance(data, dict):
        raise APIError("The health analysis service returned an invalid response.")
    return data


def _label(score: float) -> str:
    if score <= 30:
        return "Low Risk"
    if score <= 70:
        return "Moderate Risk"
    return "High Risk"


def _score(value: Any) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise APIError("The backend response is missing a valid risk score.") from exc
    if 0 <= number <= 1:
        number *= 100
    if not 0 <= number <= 100:
        raise APIError("The backend returned a risk score outside the expected range.")
    return round(number, 1)


def _recommendations(inputs: dict[str, Any], raw: list[Any]) -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    for value in raw:
        text = value if isinstance(value, str) else value.get("text", "")
        lowered = text.lower()
        category = "Lifestyle"
        if any(word in lowered for word in ("sugar", "salt", "calorie", "diet", "food")):
            category = "Diet"
        elif any(word in lowered for word in ("walk", "exercise", "activity")):
            category = "Exercise"
        elif "sleep" in lowered:
            category = "Sleep"
        elif any(word in lowered for word in ("water", "hydrat")):
            category = "Hydration"
        items.append(
            {
                "category": category,
                "title": f"{category} action",
                "text": text,
                "priority": "High Priority" if "consult" in lowered else "Medium Priority",
            }
        )

    defaults = [
        {
            "category": "Hydration",
            "title": "Hydrate consistently",
            "text": "Keep water available through the day and choose it over sugary drinks.",
            "priority": "Low Priority",
        },
        {
            "category": "Lifestyle",
            "title": "Track key health markers",
            "text": "Recheck blood pressure and glucose periodically with clinical guidance.",
            "priority": "Medium Priority",
        },
    ]
    if inputs["physical_activity"] < 5:
        defaults.append(
            {
                "category": "Exercise",
                "title": "Build a walking routine",
                "text": "Work toward 30 minutes of moderate movement on most days.",
                "priority": "High Priority" if inputs["physical_activity"] < 2 else "Medium Priority",
            }
        )
    if inputs["sleep"] < 7:
        defaults.append(
            {
                "category": "Sleep",
                "title": "Protect a seven-hour sleep window",
                "text": "Use a consistent bedtime and reduce bright screens before sleep.",
                "priority": "High Priority",
            }
        )
    if inputs["glucose"] > 100 or inputs["bmi"] >= 25:
        defaults.append(
            {
                "category": "Diet",
                "title": "Favor high-fiber meals",
                "text": "Prioritize vegetables, whole grains, pulses, and minimally processed foods.",
                "priority": "High Priority" if inputs["glucose"] > 125 else "Medium Priority",
            }
        )
    existing = {item["text"] for item in items}
    items.extend(item for item in defaults if item["text"] not in existing)
    return items


def _insights(inputs: dict[str, Any], diabetes: float, heart: float) -> list[str]:
    insights: list[str] = []
    if inputs["glucose"] > 125:
        insights.append("Elevated fasting glucose is an important contributor to diabetes risk.")
    elif inputs["glucose"] > 100:
        insights.append("Glucose is above the usual fasting range and is worth monitoring.")
    if inputs["blood_pressure"] >= 140:
        insights.append("Higher systolic blood pressure may be increasing cardiovascular risk.")
    elif inputs["blood_pressure"] >= 120:
        insights.append("Blood pressure is slightly elevated; regular checks can reveal the trend.")
    if inputs["bmi"] >= 30:
        insights.append("BMI is in a higher range associated with cardiometabolic strain.")
    elif inputs["bmi"] >= 25:
        insights.append("BMI is above the standard healthy range and may influence both estimates.")
    if inputs["sleep"] < 7:
        insights.append("Short sleep duration can make metabolic and cardiovascular health harder to manage.")
    if not insights:
        insights.append("The entered health markers are broadly favorable; maintain regular preventive screening.")
    if max(diabetes, heart) > 70:
        insights.append("One or more estimates are high enough to merit timely clinical follow-up.")
    return insights[:3]


def _normalize_combined(data: dict[str, Any], inputs: dict[str, Any]) -> dict[str, Any]:
    required = ("diabetes_risk", "heart_risk")
    if not all(key in data for key in required):
        raise APIError("The backend response did not include both required risk estimates.")
    diabetes = _score(data["diabetes_risk"])
    heart = _score(data["heart_risk"])
    confidence = float(data.get("confidence_score", 0.75))
    if confidence > 1:
        confidence /= 100
    return {
        "diabetes_risk": diabetes,
        "heart_risk": heart,
        "diabetes_label": data.get("diabetes_label", _label(diabetes)),
        "heart_label": data.get("heart_label", _label(heart)),
        "confidence_score": max(0.0, min(confidence, 1.0)),
        "diabetes_prediction": "Positive signal" if diabetes > 50 else "Negative signal",
        "heart_prediction": "Positive signal" if heart > 50 else "Negative signal",
        "recommendations": _recommendations(inputs, data.get("recommendations", [])),
        "insights": _insights(inputs, diabetes, heart),
    }


def _legacy_payloads(inputs: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    diabetes = {
        "pregnancies": 0,
        "glucose": inputs["glucose"],
        "bloodpressure": inputs["blood_pressure"],
        "skinthickness": 20.0,
        "insulin": 80.0,
        "bmi": inputs["bmi"],
        "diabetespedigreefunction": 0.47,
        "age": inputs["age"],
    }
    heart = {
        "age": inputs["age"],
        "resting_bp": inputs["blood_pressure"],
        "cholesterol": 200.0,
        "max_heart_rate": max(80.0, 220.0 - inputs["age"]),
        "oldpeak": 0.0,
        "sex_male": 1 if inputs["gender"] == "Male" else 0,
        "restecg_normal": 1,
        "slope_upsloping": 1,
    }
    return diabetes, heart


def _normalize_legacy(
    diabetes_data: dict[str, Any],
    heart_data: dict[str, Any],
    inputs: dict[str, Any],
) -> dict[str, Any]:
    diabetes_result = diabetes_data.get("result", {})
    heart_result = heart_data.get("result", {})
    diabetes = _score(diabetes_result.get("risk_score"))
    heart = _score(heart_result.get("risk_score"))
    confidence = (
        max(diabetes / 100, 1 - diabetes / 100)
        + max(heart / 100, 1 - heart / 100)
    ) / 2
    raw_recommendations = (
        diabetes_data.get("recommendations", []) + heart_data.get("recommendations", [])
    )
    return {
        "diabetes_risk": diabetes,
        "heart_risk": heart,
        "diabetes_label": _label(diabetes),
        "heart_label": _label(heart),
        "confidence_score": round(confidence, 2),
        "diabetes_prediction": (
            "Positive signal" if diabetes_result.get("prediction") else "Negative signal"
        ),
        "heart_prediction": (
            "Positive signal" if heart_result.get("prediction") else "Negative signal"
        ),
        "recommendations": _recommendations(inputs, raw_recommendations),
        "insights": _insights(inputs, diabetes, heart),
    }


def get_prediction(inputs: dict[str, Any]) -> dict[str, Any]:
    """Request and normalize a combined health-risk prediction."""
    combined_payload = {
        "age": inputs["age"],
        "gender": inputs["gender"],
        "bmi": inputs["bmi"],
        "sleep": inputs["sleep"],
        "physical_activity": inputs["physical_activity"],
        "smoking": inputs["smoking"],
        "alcohol": inputs["alcohol"],
        "glucose": inputs["glucose"],
        "blood_pressure": inputs["blood_pressure"],
    }
    try:
        return _normalize_combined(_post("/predict", combined_payload), inputs)
    except APIError as combined_error:
        if "unavailable" in str(combined_error).lower():
            raise combined_error
        diabetes_payload, heart_payload = _legacy_payloads(inputs)
        try:
            diabetes_data = _post("/predict/diabetes", diabetes_payload)
            heart_data = _post("/predict/heart", heart_payload)
            return _normalize_legacy(diabetes_data, heart_data, inputs)
        except APIError as legacy_error:
            raise legacy_error
