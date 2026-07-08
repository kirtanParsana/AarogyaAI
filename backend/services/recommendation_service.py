def generate_recommendations(data):

    recommendations = []

    if data.get("bmi", 0) > 30:
        recommendations.append(
            "Reduce calorie intake and exercise regularly."
        )

    if data.get("bloodpressure", 0) > 140:
        recommendations.append(
            "Monitor blood pressure and reduce salt intake."
        )

    if data.get("glucose", 0) > 140:
        recommendations.append(
            "Reduce sugar consumption and consult a physician."
        )

    return recommendations