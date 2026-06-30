import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:password@localhost/cyberdb"
)

MODEL_PATH = "ml/model.pkl"

RISK_THRESHOLD = 70

LOG_FILE = "logs/attacks.log"

BLOCKED_LOG = "logs/blocked_ips.log"