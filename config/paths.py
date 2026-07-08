from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_DIR = ROOT_DIR / "data/raw"
PROCESSED_DATA_DIR = ROOT_DIR / "data/processed"

MODEL_DIR = ROOT_DIR / "backend/models"
ARTIFACTS_DIR = ROOT_DIR / "artifacts"