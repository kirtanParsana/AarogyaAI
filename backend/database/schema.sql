-- =========================================
-- AAROGYAAI DATABASE SCHEMA
-- =========================================


-- =========================================
-- USERS TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    age INTEGER NOT NULL,

    gender TEXT NOT NULL,

    height_cm REAL NOT NULL,

    weight_kg REAL NOT NULL,

    bmi REAL NOT NULL,

    sleep_hours REAL NOT NULL,

    activity_level TEXT NOT NULL,

    smoking BOOLEAN NOT NULL,

    alcohol BOOLEAN NOT NULL,

    glucose_level REAL NOT NULL,

    blood_pressure REAL NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);



-- =========================================
-- PREDICTIONS TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS predictions (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER NOT NULL,

    diabetes_risk TEXT NOT NULL,

    diabetes_probability REAL NOT NULL,

    heart_risk TEXT NOT NULL,

    heart_probability REAL NOT NULL,

    confidence_score REAL NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(user_id) REFERENCES users(id)
);



-- =========================================
-- RECOMMENDATIONS TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS recommendations (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    prediction_id INTEGER NOT NULL,

    category TEXT NOT NULL,

    recommendation_text TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(prediction_id) REFERENCES predictions(id)
);



-- =========================================
-- REPORTS TABLE
-- =========================================

CREATE TABLE IF NOT EXISTS reports (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER NOT NULL,

    report_path TEXT NOT NULL,

    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(user_id) REFERENCES users(id)
);



-- =========================================
-- INDEXES
-- =========================================

CREATE INDEX idx_user_predictions
ON predictions(user_id);

CREATE INDEX idx_prediction_recommendations
ON recommendations(prediction_id);