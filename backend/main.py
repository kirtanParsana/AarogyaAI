from fastapi import FastAPI
from backend.routes.prediction import router as prediction_router
from backend.routes.reports import router as report_router
from backend.routes.history import router as history_router
from contextlib import asynccontextmanager
from backend.services.model_registry import load_models

@asynccontextmanager
async def lifespan(app: FastAPI):
    load_models()
    yield

app = FastAPI(
    title="AarogyaAI API",
    description="AI Health Risk Prediction Backend",
    version="1.0.0",
    lifespan=lifespan,
)

@app.get("/")
def root():
    return {
        "message": "AarogyaAI Backend Running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

app.include_router(prediction_router)
app.include_router(report_router)
app.include_router(history_router)