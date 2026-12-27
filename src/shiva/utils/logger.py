
"""
SHIVA - Logging Configuration
Handles application event and error logging.
"""

import logging
from pathlib import Path


def setup_logging() -> logging.Logger:
    """Configure and return the SHIVA application logger."""

    logger = logging.getLogger("shiva")

    logger.setLevel(logging.INFO)
    logger.propagate = False

    # Avoid adding duplicate handlers
    if logger.handlers:
        return logger

    # Find the project root directory
    project_root = Path(__file__).resolve().parents[3]

    # Create the logs directory
    log_directory = project_root / "logs"
    log_directory.mkdir(parents=True, exist_ok=True)

    # Configure log file
    log_file = log_directory / "shiva.log"

    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )

    # Configure log format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger
