# config.py
from dotenv import load_dotenv
import os

load_dotenv()  # ✅ loads variables from .env file

WAQI_API_TOKEN = os.getenv("WAQI_API_TOKEN")
WAQI_TOKEN = WAQI_API_TOKEN       # backward compat
WAQI_BASE_URL = "https://api.waqi.info/feed/geo:"

# ✅ Safety check — crash early if key is missing
if not WAQI_API_TOKEN:
    raise ValueError("WAQI_API_TOKEN is not set in .env file!")