from pydantic import BaseModel

class HealthInput(BaseModel):
    age: int
    gender: str
    height_cm: float
    weight_kg: float
    sleep_hours: float
    activity_level: str
    smoking: bool
    alcohol: bool
    glucose_level: float
    blood_pressure: float