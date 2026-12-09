import logging
import sys
from typing import Optional

def get_configured_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """
    Returns a pre-configured logger instance for the application.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

def log_data_summary(logger: logging.Logger, data: list) -> None:
    """
    Utility for logging structural summaries of datasets.
    """
    if not data:
        logger.warning("Provided data collection is empty.")
        return

    count = len(data)
    sample_type = type(data[0]).__name__
    logger.info(f"Processed {count} items of type {sample_type}")

if __name__ == "__main__":
    test_logger = get_configured_logger("utils_test")
    log_data_summary(test_logger, [1, 2, 3])