import joblib

from config.paths import MODEL_DIR

diabetes_model = None
heart_model = None


def load_models():
    global diabetes_model, heart_model

    diabetes_model = joblib.load(
        MODEL_DIR / "diabetes_model.pkl"
    )

    heart_model = joblib.load(
        MODEL_DIR / "heart_model.pkl"
    )


def get_diabetes_model():
    return diabetes_model


def get_heart_model():
    return heart_model