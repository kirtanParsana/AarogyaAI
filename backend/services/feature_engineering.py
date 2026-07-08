import pandas as pd


def create_diabetes_features(data):

    df = pd.DataFrame([data])

    df["bmi_category"] = (
        df["bmi"] > 30
    ).astype(int)

    df["glucose_risk"] = (
        df["glucose"] > 140
    ).astype(int)

    df["age_group"] = (
        df["age"] > 45
    ).astype(int)

    df["metabolic_risk_score"] = (
        df["glucose"] +
        df["bmi"] +
        df["bloodpressure"]
    )

    df["insulin_glucose_ratio"] = (
        df["insulin"] /
        (df["glucose"] + 1)
    )

    df["high_pregnancy_risk"] = (
        df["pregnancies"] >= 4
    ).astype(int)

    return df



def create_heart_features(data):

    df = pd.DataFrame([data])

    # Engineered features

    df["bp_category"] = (
        df["resting_bp"] > 140
    ).astype(int)

    df["cholesterol_risk"] = (
        df["cholesterol"] > 240
    ).astype(int)

    df["heart_stress_index"] = (
        df["resting_bp"] * df["oldpeak"]
    )

    df["exercise_tolerance"] = (
        df["max_heart_rate"] - df["age"]
    )

    df["cardiac_risk_score"] = (
        df["resting_bp"] +
        df["cholesterol"] +
        df["oldpeak"]
    )

    # Rename columns EXACTLY as training

    df["sex_Male"] = df.pop("sex_male")

    df["dataset_Hungary"] = df.pop("dataset_hungary")

    df["dataset_Switzerland"] = df.pop(
        "dataset_switzerland"
    )

    df["dataset_VA Long Beach"] = df.pop(
        "dataset_va_long_beach"
    )

    df["cp_atypical angina"] = df.pop(
        "cp_atypical_angina"
    )

    df["cp_non-anginal"] = df.pop(
        "cp_non_anginal"
    )

    df["cp_typical angina"] = df.pop(
        "cp_typical_angina"
    )

    df["fbs_True"] = df.pop(
        "fbs_true"
    )

    df["exang_True"] = df.pop(
        "exang_true"
    )

    df["restecg_st-t abnormality"] = df.pop(
        "restecg_st_t_abnormality"
    )

    # Missing feature expected by model

    df["id"] = 0

    # Reorder EXACTLY as model expects

    columns = [
        'id',
        'age',
        'resting_bp',
        'cholesterol',
        'max_heart_rate',
        'oldpeak',
        'sex_Male',
        'dataset_Hungary',
        'dataset_Switzerland',
        'dataset_VA Long Beach',
        'cp_atypical angina',
        'cp_non-anginal',
        'cp_typical angina',
        'fbs_True',
        'restecg_normal',
        'restecg_st-t abnormality',
        'exang_True',
        'slope_flat',
        'slope_upsloping',
        'bp_category',
        'cholesterol_risk',
        'heart_stress_index',
        'exercise_tolerance',
        'cardiac_risk_score'
    ]

    return df[columns]