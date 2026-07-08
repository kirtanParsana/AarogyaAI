from backend.database.db import engine, Base
from .models import PredictionHistory

def create_tables():
    Base.metadata.create_all(bind=engine)