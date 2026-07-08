from recommendation_service import (
    generate_recommendations
)

sample_user = {
    "bmi": 34,
    "sleep_hours": 5,
    "glucose": 180
}

recommendations = generate_recommendations(
    user_data=sample_user,
    diabetes_probability=0.85,
    heart_probability=0.72
)

for rec in recommendations:
    print(rec)