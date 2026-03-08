"""Application configuration for the Department of Liberal Arts website."""

import os
from pathlib import Path

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent

# Instance folder (used for database and runtime files)
INSTANCE_PATH = BASE_DIR / "instance"


class Config:
    # Secret key used for sessions and CSRF protection
    SECRET_KEY = os.environ.get("SECRET_KEY") or "liberal-arts-christ-bgr-dev-key"

    # Database configuration (SQLite)
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or (
        "sqlite:///" + str(INSTANCE_PATH / "site.db")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # File upload configuration
    MAX_CONTENT_LENGTH = 4 * 1024 * 1024  # 4 MB max upload size
    UPLOAD_FOLDER = BASE_DIR / "static" / "uploads"

    # Session security settings
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # Pagination for notices
    NOTICES_PER_PAGE = 10

    # Allowed file extensions for uploads
    ALLOWED_EXTENSIONS = {"pdf", "doc", "docx", "png", "jpg", "jpeg"}