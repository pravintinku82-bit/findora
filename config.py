"""
Findora - Configuration File
Holds all app-wide settings and database credentials.
Values are pulled from environment variables when available,
with sensible local-dev defaults for quick setup.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Flask
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "findora-dev-secret-change-me"
    )

    DEBUG = os.environ.get(
        "FLASK_DEBUG",
        "True"
    ) == "True"

    # MySQL Database
    MYSQL_HOST = os.environ.get(
        "MYSQL_HOST",
        "localhost"
    )

    MYSQL_USER = os.environ.get(
        "MYSQL_USER",
        "root"
    )

    MYSQL_PASSWORD = os.environ.get(
        "MYSQL_PASSWORD",
        "pravin2307"
    )

    MYSQL_DB = os.environ.get(
        "MYSQL_DB",
        "findora_db"
    )

    MYSQL_PORT = int(
        os.environ.get(
            "MYSQL_PORT",
            3306
        )
    )

    MYSQL_CURSORCLASS = "DictCursor"

    # Cloudinary
    CLOUDINARY_CLOUD_NAME = os.environ.get(
        "CLOUDINARY_CLOUD_NAME"
    )

    CLOUDINARY_API_KEY = os.environ.get(
        "CLOUDINARY_API_KEY"
    )

    CLOUDINARY_API_SECRET = os.environ.get(
        "CLOUDINARY_API_SECRET"
    )

    # File Uploads
    UPLOAD_FOLDER = os.path.join(
        "static",
        "uploads"
    )

    ALLOWED_EXTENSIONS = {
        "png",
        "jpg",
        "jpeg",
        "webp"
    }

    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB

    # Session
    SESSION_TYPE = "filesystem"
    SESSION_PERMANENT = False