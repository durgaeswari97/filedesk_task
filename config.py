"""Settings, read from environment variables (.env locally)."""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.environ["SECRET_KEY"]
    DB = dict(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "webapp"),
    )
    DB_SSL_CA = os.getenv("DB_SSL_CA")  # needed by most cloud MySQL hosts
    UPLOAD_DIR = os.path.abspath(os.getenv("UPLOAD_DIR", "uploads"))
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB per request
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv("COOKIE_SECURE", "0") == "1"
