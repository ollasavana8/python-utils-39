import os
from typing import Final

# Application configuration constants
APP_NAME: Final[str] = "python-utils-39"
DEFAULT_ENCODING: Final[str] = "utf-8"

# File system related constants
TEMP_DIR: Final[str] = os.getenv("TEMP_DIR", "/tmp/app_data")
MAX_FILE_SIZE_MB: Final[int] = 100

# Retry policy configuration
MAX_RETRIES: Final[int] = 3
RETRY_DELAY_SECONDS: Final[float] = 1.5

# Timeouts
CONNECT_TIMEOUT: Final[int] = 10
READ_TIMEOUT: Final[int] = 30

# Common status codes
STATUS_SUCCESS: Final[int] = 200
STATUS_CREATED: Final[int] = 201
STATUS_BAD_REQUEST: Final[int] = 400
STATUS_NOT_FOUND: Final[int] = 404
STATUS_SERVER_ERROR: Final[int] = 500

# Log formats and levels
LOG_FORMAT: Final[str] = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_LEVEL_DEFAULT: Final[str] = "INFO"

# Environment validation
SUPPORTED_ENVIRONMENTS: Final[list[str]] = ["dev", "staging", "prod"]