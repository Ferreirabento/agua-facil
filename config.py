import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.environ.get("AGUA_FACIL_SECRET_KEY", "desenvolvimento-agua-facil-local")
    DATABASE = os.environ.get("AGUA_FACIL_DATABASE", str(BASE_DIR / "instance" / "agua_facil.sqlite3"))
    MAX_CONTENT_LENGTH = 1 * 1024 * 1024
