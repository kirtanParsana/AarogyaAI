from pydantic import BaseModel
from typing import List

class RiskPrediction(BaseModel):
    level: str
    probability: float

class PredictionResponse(BaseModel):
    bmi: float
    diabetes_risk: RiskPrediction
    heart_risk: RiskPrediction
    top_factors: List[str]
    recommendations: List[str]