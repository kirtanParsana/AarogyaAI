from pydantic import BaseModel

class HeartInput(BaseModel):

    age: int
    resting_bp: float
    cholesterol: float
    max_heart_rate: float
    oldpeak: float

    sex_male: int

    dataset_hungary: int = 0
    dataset_switzerland: int = 0
    dataset_va_long_beach: int = 0

    cp_atypical_angina: int = 0
    cp_non_anginal: int = 0
    cp_typical_angina: int = 0

    fbs_true: int = 0

    restecg_normal: int = 0
    restecg_st_t_abnormality: int = 0

    exang_true: int = 0

    slope_flat: int = 0
    slope_upsloping: int = 0