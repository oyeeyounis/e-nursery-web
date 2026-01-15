# development.py
"""
Development-specific Django settings.
Avoids using 'from .base import *' for better linting and clarity.
"""

from . import base as base_settings

# Pull all uppercase settings from base into this module
for setting in dir(base_settings):
    if setting.isupper():
        globals()[setting] = getattr(base_settings, setting)


# -----------------------
# Static Files (REQUIRED for debug_toolbar)
# -----------------------
STATIC_URL = "/static/"
STATICFILES_DIRS = [base_settings.BASE_DIR / "static"]
STATIC_ROOT = base_settings.BASE_DIR / "staticfiles"



# -----------------------
# Basic Settings
# -----------------------
DEBUG = True
ALLOWED_HOSTS = base_settings.ALLOWED_HOSTS + ["localhost", "127.0.0.1", "0.0.0.0", "*"]

# -----------------------
# Database Configuration
# -----------------------
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": base_settings.BASE_DIR / "db.sqlite3",
    }
}

# -----------------------
# Installed Apps
# -----------------------

INSTALLED_APPS = base_settings.INSTALLED_APPS + [
    "django_extensions",
    "tailwind",
    "django_browser_reload",
]

MIDDLEWARE = base_settings.MIDDLEWARE + [
    "django_browser_reload.middleware.BrowserReloadMiddleware",
]

if DEBUG:
    INSTALLED_APPS += ["debug_toolbar"]
    MIDDLEWARE = ["debug_toolbar.middleware.DebugToolbarMiddleware"] + MIDDLEWARE 



# -----------------------
# Email Backend
# -----------------------
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# -----------------------
# Logging Configuration
# -----------------------
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "INFO",
    },
}

# -----------------------
# Tailwind Settings
# -----------------------
TAILWIND_APP_NAME = "tailwind"
TAILWIND_MODE = "watch"
# NPM_BIN_PATH = "/usr/local/bin/npm"

# -----------------------
# Optional Staticfiles Finders (if needed)
# -----------------------
# STATICFILES_FINDERS = [
#     "django.contrib.staticfiles.finders.FileSystemFinder",
#     "django.contrib.staticfiles.finders.AppDirectoriesFinder",
#     "compressor.finders.CompressorFinder",
# ]
