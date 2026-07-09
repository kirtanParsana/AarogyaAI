# 🩺 AarogyaAI

<p align="center">
  <img src="docs/images/banner.png" alt="AarogyaAI Banner" width="100%">
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.136-green?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![XGBoost](https://img.shields.io/badge/XGBoost-Model-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

</p>

<p align="center">

**AI-Powered Preventive Healthcare Risk Prediction Platform**

Predict Diabetes & Heart Disease Risk using Machine Learning with Explainable AI, Personalized Recommendations, and Interactive Dashboards.

</p>

---

# 📖 Overview

AarogyaAI is an end-to-end AI healthcare platform that predicts the risk of chronic diseases such as **Diabetes** and **Heart Disease** using machine learning models trained on real-world healthcare datasets.

The platform combines:

- Machine Learning
- Explainable AI (SHAP)
- FastAPI REST Backend
- Streamlit Frontend
- Personalized Recommendation Engine
- Interactive Dashboard
- PDF Health Reports

to provide an intelligent preventive healthcare solution.

---

# ✨ Features

## 🤖 AI Prediction

- Diabetes Risk Prediction
- Heart Disease Risk Prediction
- Probability Score
- Risk Classification
- Confidence Estimation

---

## 📊 Dashboard

- Risk Score Visualization
- Health Insights
- Risk Indicators
- Interactive Charts
- Personalized Recommendations

---

## 🧠 Explainable AI

- SHAP Explainability
- Feature Importance
- Model Transparency

---

## 📄 Reports

- Downloadable PDF Report
- Personalized Health Summary
- Lifestyle Recommendations

---

## ⚙ Backend

- FastAPI REST API
- Modular Service Architecture
- Pydantic Validation
- SQLite Database

---

## 🎨 Frontend

- Streamlit Multi-page Application
- Responsive Layout
- Modern Dashboard
- User-friendly Forms

---

# 🏗️ System Architecture

```text
                    User
                      │
                      ▼
          Streamlit Frontend
                      │
                 REST API
                      │
                      ▼
              FastAPI Backend
                      │
      ┌───────────────┼───────────────┐
      ▼               ▼               ▼
Prediction      Recommendation     Reports
 Engine             Engine          Engine
      │
      ▼
Machine Learning Models
      │
      ▼
SQLite Database
```

---

# 🛠 Tech Stack

## Programming

- Python 3.11

## Machine Learning

- Scikit-learn
- XGBoost
- SHAP
- Pandas
- NumPy

## Backend

- FastAPI
- Uvicorn
- Pydantic
- SQLAlchemy

## Frontend

- Streamlit
- Plotly

## Database

- SQLite

## Visualization

- Matplotlib
- Seaborn
- Plotly

## Development

- Git
- GitHub
- Jupyter Notebook

---

# 📂 Project Structure

```text
AarogyaAI
│
├── backend/
│   ├── routes/
│   ├── services/
│   ├── schemas/
│   ├── database/
│   ├── models/
│   └── utils/
│
├── frontend/
│   ├── pages/
│   ├── services/
│   ├── assets/
│   └── utils/
│
├── src/
│   ├── preprocessing/
│   ├── features/
│   ├── training/
│   ├── evaluation/
│   └── explainability/
│
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── notebooks/
├── artifacts/
├── config/
├── docs/
├── requirements.txt
└── README.md
```

---

# 📊 Machine Learning Pipeline

```text
Raw Data
    │
    ▼
Data Cleaning
    │
    ▼
EDA
    │
    ▼
Feature Engineering
    │
    ▼
Model Training
    │
    ▼
Model Evaluation
    │
    ▼
Explainability (SHAP)
    │
    ▼
Deployment
```

---

# 📡 API Endpoints

## Health Check

```
GET /
```

---

## Predict Diabetes

```
POST /predict/diabetes
```

---

## Predict Heart Disease

```
POST /predict/heart
```

---

## Health Status

```
GET /health
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/kirtanParsana/AarogyaAI.git

cd AarogyaAI
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### macOS/Linux

```bash
python3.11 -m venv .venv

source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running Backend

```bash
uvicorn backend.main:app --reload
```

Backend:

```
http://127.0.0.1:8000
```

Swagger Docs:

```
http://127.0.0.1:8000/docs
```

---

# ▶ Running Frontend

```bash
python -m streamlit run frontend/app.py
```

Frontend:

```
http://localhost:8501
```

---

# 📷 Screenshots

> Screenshots will be added after the UI redesign.

- Home
- Health Assessment
- Dashboard
- Recommendations
- PDF Report

---

# 📈 Current Progress

| Module | Status |
|---------|--------|
| Data Collection | ✅ |
| Data Cleaning | ✅ |
| Feature Engineering | ✅ |
| ML Training | ✅ |
| Model Evaluation | ✅ |
| Explainability | ✅ |
| Backend API | ✅ |
| Frontend | ✅ |
| Recommendation Engine | ✅ |
| Dashboard | ✅ |
| PDF Report | ✅ |
| UI Modernization | 🚧 |
| Docker | 🚧 |
| Deployment | 🚧 |

---

# 🗺️ Roadmap

- [x] Data Collection
- [x] Data Cleaning
- [x] Feature Engineering
- [x] Model Training
- [x] Explainability
- [x] Backend Development
- [x] Frontend Development
- [x] Recommendation Engine
- [ ] Modern UI
- [ ] Docker Support
- [ ] CI/CD
- [ ] Cloud Deployment
- [ ] Authentication
- [ ] PostgreSQL
- [ ] Multi-Disease Prediction
- [ ] Mobile Application

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature/new-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push

```bash
git push origin feature/new-feature
```

5. Open a Pull Request.

---

# 📄 License

This project is licensed under the MIT License.

See the **LICENSE** file for details.

---

# 👨‍💻 Author

**Kirtan Parsana**

- GitHub: https://github.com/kirtanParsana
- LinkedIn: https://www.linkedin.com/in/kirtan-parsana/

---

# ⭐ Support

If you found this project useful:

- ⭐ Star this repository
- 🍴 Fork it
- 📢 Share it with others

Your support motivates further development.

---

<p align="center">

Made with ❤️ using FastAPI, Streamlit, and Machine Learning

</p>