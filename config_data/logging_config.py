import logging
import sys
import logging.handlers

dict_config = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "base": {
            "format": "%(levelname)s | %(name)s | [%(asctime)s] |  %(message)s"
        },
    },
    "handlers": {
        "stream": {
            "class": "logging.StreamHandler",
            "level": "DEBUG",
            "formatter": "base",
            "stream": sys.stdout,
        },
        "time_rotate_handler": {
            "class": "logging.handlers.TimedRotatingFileHandler",
            "level": "DEBUG",
            "formatter": "base",
            "filename": "logs.log",
            "when": "W0",
            "interval": 4,
            "backupCount": 0
        }
    },
    "loggers": {
        "main": {
            "handlers": ["stream", "time_rotate_handler"],
            "level": "DEBUG",
            "propagate": False
        },
        "stats_handler_logger": {
            "handlers": ["stream", "time_rotate_handler"],
            "level": "DEBUG",
            "propagate": False
        },
        "fix_writing_logger": {
            "handlers": ["stream", "time_rotate_handler"],
            "level": "DEBUG",
            "propagate": False
        },
        "functions_plotting_logger": {
            "handlers": ["stream", "time_rotate_handler"],
            "level": "DEBUG",
            "propagate": False
        },
    }}
