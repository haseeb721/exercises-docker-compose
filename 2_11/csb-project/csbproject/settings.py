"""
Django settings for the CSB course project (MyNotes).

Cyber Security Base (University of Helsinki), Introduction to Cyber
Security MOOC — mandatory course project.
"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
# This key is only for running this demo app locally. It is not used
# for anything real, and the app must never be deployed publicly.
SECRET_KEY = "django-insecure-csb-demo-only-change-me-for-local-use-12345"

DEBUG = True

ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "notes",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "csbproject.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "csbproject.wsgi.application"
ASGI_APPLICATION = "csbproject.asgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Password validation is configured here, but the registration view
# (notes/views.py, flaw 4) never calls it — see the flaw comment there.
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {"min_length": 8},
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# ----------------------------------------------------------------------
# FLAW 5 — A09:2021 Security Logging and Monitoring Failures (part 2)
# There is NO logging configuration for security events. Failed login
# attempts are never written anywhere, so a brute-force attack would
# go completely unnoticed. The fix below is commented out.
# ----------------------------------------------------------------------
# FIX-START flaw-5-logging
# LOGGING = {
#     "version": 1,
#     "disable_existing_loggers": False,
#     "handlers": {
#         "security_file": {
#             "level": "WARNING",
#             "class": "logging.FileHandler",
#             "filename": BASE_DIR / "logs" / "security.log",
#         },
#     },
#     "loggers": {
#         "security": {
#             "handlers": ["security_file"],
#             "level": "WARNING",
#             "propagate": False,
#         },
#     },
# }
# FIX-END flaw-5-logging

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LOGIN_URL = "/login/"
