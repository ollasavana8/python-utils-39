"""
Custom exceptions for python-utils-39.
"""

class UtilsError(Exception):
    """Base exception for all python-utils-39 errors."""
    def __init__(self, message: str, code: int = 500) -> None:
        super().__init__(message)
        self.message = message
        self.code = code


class ConfigurationError(UtilsError):
    """Raised when configuration validation or loading fails."""
    def __init__(self, message: str) -> None:
        super().__init__(message, code=400)


class ValidationError(UtilsError):
    """Raised when data validation checks fail."""
    def __init__(self, message: str, field: str = "") -> None:
        super().__init__(message, code=422)
        self.field = field


class ProcessingError(UtilsError):
    """Raised during data processing or transformation failures."""
    def __init__(self, message: str, details: dict = None) -> None:
        super().__init__(message, code=500)
        self.details = details or {}


class ResourceNotFoundError(UtilsError):
    """Raised when a requested resource cannot be found."""
    def __init__(self, resource_name: str) -> None:
        super().__init__(f"Resource not found: {resource_name}", code=404)
        self.resource_name = resource_name
