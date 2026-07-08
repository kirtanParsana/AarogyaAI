RANDOM_STATE = 42

TEST_SIZE = 0.2

MODELS = {
    "logistic_regression": {},
    "random_forest": {
        "n_estimators": 200,
        "max_depth": 8
    },
    "xgboost": {
        "n_estimators": 300,
        "learning_rate": 0.05,
        "max_depth": 5
    }
}