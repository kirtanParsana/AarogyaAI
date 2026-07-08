from pydantic import BaseModel

class HealthInput(BaseModel):

    age: int
    bmi: float
    glucose: float
    blood_pressure: float

    sleep_hours: float
    physical_activity: float

    smoking: int
    alcohol: int