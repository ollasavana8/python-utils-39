from typing import Final, Dict, List

# Application-wide configuration constants

MAX_RETRIES: Final[int] = 3
TIMEOUT_SECONDS: Final[float] = 30.0

DEFAULT_HEADERS: Final[Dict[str, str]] = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

SUPPORTED_OPERATIONS: Final[List[str]] = [
    "create",
    "read",
    "update",
    "delete"
]

def get_timeout_threshold(multiplier: int = 1) -> float:
    """
    Calculate effective timeout based on retry multiplier.

    Args:
        multiplier: Integer factor to scale the base timeout.

    Returns:
        Calculated timeout value as a float.
    """
    return TIMEOUT_SECONDS * multiplier

class StatusCodes:
    """Collection of standard status code mappings."""
    SUCCESS: Final[int] = 200
    CREATED: Final[int] = 201
    BAD_REQUEST: Final[int] = 400
    UNAUTHORIZED: Final[int] = 401
    NOT_FOUND: Final[int] = 404
    SERVER_ERROR: Final[int] = 500