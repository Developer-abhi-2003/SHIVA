
"""
SHIVA - Logger Tests
"""

from pathlib import Path

from shiva.utils.logger import setup_logging


def test_setup_logging_creates_log_file():

    logger = setup_logging()

    logger.info("pytest logging verification")

    log_file = (
        Path(__file__).resolve().parents[1]
        / "logs"
        / "shiva.log"
    )

    assert log_file.exists()

    log_content = log_file.read_text(encoding="utf-8")

    assert "pytest logging verification" in log_content


def test_setup_logging_does_not_duplicate_handlers():

    logger = setup_logging()

    handler_count = len(logger.handlers)

    same_logger = setup_logging()

    assert same_logger is logger
    assert len(same_logger.handlers) == handler_count
