from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    Boolean,
    ForeignKey,
    Text,
    TIMESTAMP
)

from sqlalchemy.orm import relationship

from backend.database.db import Base


# =========================================
# USERS TABLE
# =========================================

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    age = Column(Integer, nullable=False)

    gender = Column(String, nullable=False)

    height_cm = Column(Float, nullable=False)

    weight_kg = Column(Float, nullable=False)

    bmi = Column(Float, nullable=False)

    sleep_hours = Column(Float, nullable=False)

    activity_level = Column(String, nullable=False)

    smoking = Column(Boolean, nullable=False)

    alcohol = Column(Boolean, nullable=False)

    glucose_level = Column(Float, nullable=False)

    blood_pressure = Column(Float, nullable=False)

    created_at = Column(TIMESTAMP)

    predictions = relationship(
        "Prediction",
        back_populates="user"
    )

    reports = relationship(
        "Report",
        back_populates="user"
    )


# =========================================
# PREDICTIONS TABLE
# =========================================

class Prediction(Base):

    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    diabetes_risk = Column(String, nullable=False)

    diabetes_probability = Column(Float, nullable=False)

    heart_risk = Column(String, nullable=False)

    heart_probability = Column(Float, nullable=False)

    confidence_score = Column(Float, nullable=False)

    created_at = Column(TIMESTAMP)

    user = relationship(
        "User",
        back_populates="predictions"
    )

    recommendations = relationship(
        "Recommendation",
        back_populates="prediction"
    )


# =========================================
# RECOMMENDATIONS TABLE
# =========================================

class Recommendation(Base):

    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)

    prediction_id = Column(
        Integer,
        ForeignKey("predictions.id")
    )

    category = Column(String, nullable=False)

    recommendation_text = Column(
        Text,
        nullable=False
    )

    created_at = Column(TIMESTAMP)

    prediction = relationship(
        "Prediction",
        back_populates="recommendations"
    )


# =========================================
# REPORTS TABLE
# =========================================

class Report(Base):

    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    report_path = Column(
        String,
        nullable=False
    )

    generated_at = Column(TIMESTAMP)

    user = relationship(
        "User",
        back_populates="reports"
    )



class PredictionHistory(Base):

    __tablename__ = "prediction_history"

    id = Column(Integer,
                primary_key=True)

    disease = Column(String)

    risk_score = Column(Float)

    risk_level = Column(String)