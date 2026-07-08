from backend.services.recommendation_rules import (
    bmi_recommendations,
    sleep_recommendations,
    glucose_recommendations,
    diabetes_risk_recommendations,
    heart_risk_recommendations,
)


def generate_recommendations(
    user_data,
    diabetes_probability,
    heart_probability,
):
    recommendations = []

    recommendations.extend(
        bmi_recommendations(
            user_data["bmi"]
        )
    )

    recommendations.extend(
        sleep_recommendations(
            user_data["sleep_hours"]
        )
    )

    recommendations.extend(
        glucose_recommendations(
            user_data["glucose"]
        )
    )

    recommendations.extend(
        diabetes_risk_recommendations(
            diabetes_probability
        )
    )

    recommendations.extend(
        heart_risk_recommendations(
            heart_probability
        )
    )

    return recommendations