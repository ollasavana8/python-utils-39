import os
import logging
from typing import Any, Dict

# Default application settings
DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3

# Configuration error handling for environment variables
def get_env_variable(key: str, default: Any = None) -> Any:
    """Retrieve environment variable with fallback handling."""
    try:
        value = os.getenv(key)
        if value is None:
            if default is None:
                raise KeyError(f"Missing required environment variable: {key}")
            return default
        return value
    except Exception as e:
        logging.error(f"Configuration retrieval error for {key}: {e}")
        return default

# Safe integer parsing for constants
def get_env_int(key: str, default: int) -> int:
    """Parses environment variables as integers with safe fallback."""
    val = os.getenv(key)
    if val is None:
        return default
    try:
        return int(val)
    except (ValueError, TypeError):
        logging.warning(f"Invalid integer for {key}, defaulting to {default}")
        return default

# Constant mapping with defensive access
CONFIG: Dict[str, Any] = {
    "timeout": get_env_int("APP_TIMEOUT", DEFAULT_TIMEOUT),
    "max_retries": get_env_int("MAX_RETRIES", MAX_RETRIES),
    "log_level": get_env_variable("LOG_LEVEL", "INFO")
}