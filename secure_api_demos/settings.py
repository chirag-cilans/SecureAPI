"""
Django settings for secure_api_demos.

Security concepts demonstrated across demo apps:
- Authentication (JWT), Authorization (RBAC), Rate Limiting, Input Validation,
  Secure File Upload, CORS, CSRF, Error Handling, API Versioning.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env from project root (DB_ENGINE, DB_NAME, etc.)
from dotenv import load_dotenv

load_dotenv(BASE_DIR / ".env")

# ---------------------------------------------------------------------------
# 8. DATABASE SECURITY DEMO (concept)
# Use environment variables for DB credentials. Never use superuser in app.
# Principle of Least Privilege: DB user should have only SELECT, INSERT,
# UPDATE, DELETE on app tables — no DROP, no CREATE DATABASE.
# For SQLite (demo) we use file path from env; for PostgreSQL use
# DB_NAME, DB_USER, DB_PASSWORD, DB_HOST from env.
# ---------------------------------------------------------------------------
SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY", "django-insecure-demo-key-change-in-production"
)

# ---------------------------------------------------------------------------
# 7. SECURE ERROR HANDLING DEMO
# In production: DEBUG=False. Users see generic messages; full errors logged.
# ---------------------------------------------------------------------------
# DEBUG = os.environ.get("DEBUG", "True").lower() in ("true", "1", "yes")

DEBUG = False


ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "rest_framework_simplejwt",
    "corsheaders",
    "authentication_demo",
    "authorization_demo",
    "rate_limit_demo",
    "validation_demo",
    "file_upload_demo",
    "csrf_demo",
    "versioning_demo",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "corsheaders.middleware.CorsMiddleware",  # 6. CORS - must be before CommonMiddleware
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",  # 9. CSRF protection
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "secure_api_demos.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "secure_api_demos.wsgi.application"

# Database: PostgreSQL when Docker env vars set; else SQLite (see README)
_db_engine = os.environ.get("DB_ENGINE", "").lower()
if _db_engine == "postgresql" or os.environ.get("DB_NAME"):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.environ.get("DB_NAME", "secure_api_demos_db"),
            "USER": os.environ.get("DB_USER", "secure_api_demos_user"),
            "PASSWORD": os.environ.get("DB_PASSWORD", ""),
            "HOST": os.environ.get("DB_HOST", "localhost"),
            "PORT": os.environ.get("DB_PORT", "5441"),
            "OPTIONS": {"connect_timeout": 10},
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": os.environ.get("DB_PATH", str(BASE_DIR / "db.sqlite3")),
        }
    }

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"
    },
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ---------------------------------------------------------------------------
# 1. AUTHENTICATION DEMO - Simple JWT
# ---------------------------------------------------------------------------
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],
    "DEFAULT_THROTTLE_CLASSES": [],
    "DEFAULT_THROTTLE_RATES": {
        "login": "5/minute",  # 3. Rate limit demo
    },
    "EXCEPTION_HANDLER": "secure_api_demos.exceptions.custom_exception_handler",
}

from datetime import timedelta

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=60),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
}

# ---------------------------------------------------------------------------
# 6. CORS DEMO - Allow only specific origin (no wildcard in production)
# ---------------------------------------------------------------------------
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
]
# Do NOT use CORS_ALLOW_ALL_ORIGINS = True in production

# ---------------------------------------------------------------------------
# 7. Secure error handling - custom handler returns generic message to client
# ---------------------------------------------------------------------------
# See secure_api_demos/exceptions.py
