from pathlib import Path

from dotenv import load_dotenv
import os

# Load .env
ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")

# Application
APP_NAME = os.getenv("APP_NAME", "AarogyaAI")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Backend
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8000"))

# URLs
BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
)

FRONTEND_URL = os.getenv(
    "FRONTEND_URL",
    "http://localhost:8501"
)

# Database
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///backend/aarogyaai.db"
)

# Models
MODEL_DIR = os.getenv(
    "MODEL_DIR",
    "backend/models"
)