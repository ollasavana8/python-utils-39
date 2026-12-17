import logging

class AppError(Exception):
    """Base class for all library-specific exceptions."""
    def __init__(self, message: str, status_code: int = 500):
        super().__init__(message)
        self.message = message
        self.status_code = status_code

class ValidationError(AppError):
    """Raised when input validation fails for utility functions."""
    def __init__(self, message: str, field: str = None):
        super().__init__(message, status_code=400)
        self.field = field

class ConfigurationError(AppError):
    """Raised when environment or config variables are missing or invalid."""
    pass

class ProcessingError(AppError):
    """Raised during utility execution failures caused by external factors."""
    pass

class ResourceNotFoundError(AppError):
    """Raised when a requested resource, file, or key is missing."""
    def __init__(self, resource_name: str, identifier: str):
        detail = f"{resource_name} '{identifier}' could not be located"
        super().__init__(detail, status_code=404)

def log_exception(exc: Exception) -> None:
    """Global utility for structured logging of application errors."""
    logger = logging.getLogger('python-utils-39')
    if isinstance(exc, AppError):
        logger.warning(f"[{exc.__class__.__name__}] {exc.message} (Code: {exc.status_code})")
    else:
        logger.exception("Unexpected error occurred in utility context")
