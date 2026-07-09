from pydantic import BaseModel


class HealthInput(BaseModel):
    age: int
    gender: str

    bmi: float
    glucose: float
    blood_pressure: float

    sleep: float
    physical_activity: float

    smoking: int
    alcohol: int