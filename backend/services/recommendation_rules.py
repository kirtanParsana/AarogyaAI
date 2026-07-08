# recommendation_rules.py

from enum import Enum
from backend.services.recommendation_templates import *

class Severity(str, Enum):
    LOW = "LOW"
    MODERATE = "MODERATE"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


def create_recommendation(
    category,
    severity,
    message
):
    return {
        "category": category,
        "severity": severity,
        "message": message
    }


def bmi_recommendations(bmi):

    recommendations = []

    if bmi >= 30:
        recommendations.append(
            create_recommendation(
                category="Diet",
                severity=Severity.HIGH,
                message=DIET_RECOMMENDATIONS["high_bmi"]
            )
        )

        recommendations.append(
            create_recommendation(
                category="Activity",
                severity=Severity.HIGH,
                message=ACTIVITY_RECOMMENDATIONS["obese"]
            )
        )

    return recommendations


def sleep_recommendations(sleep_hours):

    recommendations = []

    if sleep_hours < 5:

        recommendations.append(
            create_recommendation(
                category="Sleep",
                severity=Severity.CRITICAL,
                message=SLEEP_RECOMMENDATIONS["very_low_sleep"]
            )
        )

    elif sleep_hours < 7:

        recommendations.append(
            create_recommendation(
                category="Sleep",
                severity=Severity.HIGH,
                message=SLEEP_RECOMMENDATIONS["low_sleep"]
            )
        )

    return recommendations


def glucose_recommendations(glucose):

    recommendations = []

    if glucose >= 140:

        recommendations.append(
            create_recommendation(
                category="Diet",
                severity=Severity.CRITICAL,
                message=DIET_RECOMMENDATIONS["high_glucose"]
            )
        )

    return recommendations


def diabetes_risk_recommendations(probability):

    recommendations = []

    if probability >= 0.70:

        recommendations.append(
            create_recommendation(
                category="Medical",
                severity=Severity.CRITICAL,
                message=MEDICAL_RECOMMENDATIONS[
                    "high_diabetes_risk"
                ]
            )
        )

    return recommendations


def heart_risk_recommendations(probability):

    recommendations = []

    if probability >= 0.70:

        recommendations.append(
            create_recommendation(
                category="Medical",
                severity=Severity.CRITICAL,
                message=MEDICAL_RECOMMENDATIONS[
                    "high_heart_risk"
                ]
            )
        )

        recommendations.append(
            create_recommendation(
                category="Activity",
                severity=Severity.HIGH,
                message=ACTIVITY_RECOMMENDATIONS[
                    "high_heart_risk"
                ]
            )
        )

    return recommendations


