from pydantic import BaseModel

class DiabetesInput(BaseModel):

    pregnancies: int
    glucose: float
    bloodpressure: float
    skinthickness: float
    insulin: float
    bmi: float
    diabetespedigreefunction: float
    age: int