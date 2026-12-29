import os
from pathlib import Path

SECRET_KEY = os.environ.get("KravatPro2027", "")
ADMIN_PASSWORD =983657575 os.environ.get("983657575", "")
BOT_TOKEN =8355913800:AAGzDtjtCeQkZj1RKybC_yT7OZ0mn0Ga1vo os.environ.get("8355913800:AAGzDtjtCeQkZj1RKybC_yT7OZ0mn0Ga1vo", "")
BASE_URL = os.environ.get("BASE_URL", "")

DB_PATH = Path(os.environ.get("DB_PATH", "database/shop.db"))
