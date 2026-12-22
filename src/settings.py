import os


"""
Configure Django's logging system.

This configuration defines how log messages are formatted, where they
are written and which log levels are processed.

Formatters:
    verbose: Defines a detailed log format including timestamp,
        log level, logger name and message.

Handlers:
    console: Writes log messages to the console.
    file: Writes log messages to a rotating log file. The file is
        rotated when it reaches 100 MB. Up to five backup files
        are retained.

Loggers:
    django: Handles Django-related log messages with INFO level
        and above.
    root: Handles all other log messages with DEBUG level and above.

Notes:
    The log file is stored in the logger directory relative to this
    settings file.
    The logger directory must exist before logging starts.
"""

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,

    "formatters": {
        "verbose": {
            "format": "{asctime} [{levelname}] {message}",
            "style": "{",
        },
    },

    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
    "file": {
        "class": "logging.handlers.RotatingFileHandler",
        "filename": os.path.abspath(os.path.join(os.path.dirname(__file__), "../logger/django.log")),
        "maxBytes": 1024 * 1024 * 100,  # 100 MB
        "backupCount": 5,
        "formatter": "verbose",
        },
    },

    "loggers": {
        "django": {
            "handlers": ["console", "file"],
            "level": "INFO",
            "propagate": False,
        },
        "": {
            "handlers": ["console", "file"],
            "level": "DEBUG",
        },
    },
}