class UtilsError(Exception):
    """Base exception for all python-utils-39 errors."""
    pass

class ConfigurationError(UtilsError):
    """Raised when configuration values are invalid or missing."""
    def __init__(self, key: str, message: str = "Invalid configuration"):
        self.key = key
        self.message = f"{message}: '{key}'"
        super().__init__(self.message)

class ProcessingError(UtilsError):
    """Raised when data processing encounters an unexpected edge case."""
    def __init__(self, payload: Any, reason: str):
        self.payload = payload
        self.reason = reason
        super().__init__(f"Failed to process payload: {reason}")

class ValidationError(UtilsError):
    """Raised when input validation fails against defined rules."""
    def __init__(self, field: str, value: Any, constraint: str):
        self.field = field
        self.value = value
        self.constraint = constraint
        super().__init__(f"Validation failed for '{field}' (value: {value}): must satisfy {constraint}")

def handle_exceptions(func):
    """Decorator to catch and wrap generic exceptions into custom utils errors."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except UtilsError:
            raise
        except Exception as e:
            raise ProcessingError(args, str(e)) from e
    return wrapper
