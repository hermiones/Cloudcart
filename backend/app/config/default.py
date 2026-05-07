import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class DefaultConfig:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'sqlite:///cloudcart.db'  # Use SQLite for development if no DATABASE_URL set
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'replace-with-secure-secret')
    JWT_ACCESS_TOKEN_EXPIRES = 3600
    PROPAGATE_EXCEPTIONS = True
    JSON_SORT_KEYS = False
