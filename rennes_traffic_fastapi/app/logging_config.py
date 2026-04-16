import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from .config import settings


LOGGER_NAME = "rennes_traffic"


def configure_logging() -> logging.Logger:
    settings.logs_dir.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(LOGGER_NAME)
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if logger.handlers:
        return logger

    error_log_path = Path(settings.logs_dir) / settings.error_log_filename
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(name)s | %(module)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    error_file_handler = RotatingFileHandler(
        filename=error_log_path,
        maxBytes=1_000_000,
        backupCount=5,
        encoding="utf-8",
    )
    error_file_handler.setLevel(logging.ERROR)
    error_file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(error_file_handler)
    logger.addHandler(console_handler)
    return logger


logger = configure_logging()
