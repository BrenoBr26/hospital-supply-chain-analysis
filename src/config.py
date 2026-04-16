from pathlib import Path

from dotenv import load_dotenv
import os

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
TRANSLATED_DIR = DATA_DIR / "translated"

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://hospital:hospital123@localhost:5432/hospital_supply_chain",
)

KAGGLE_DATASET = "vanpatangan/hospital-supply-chain"
