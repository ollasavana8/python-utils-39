class UtilityError(Exception):
    """Base exception class for all python-utils-39 errors."""
    pass


class ConfigurationError(UtilityError):
    """Raised when configuration data is invalid or missing."""
    def __init__(self, key: str, message: str = "Invalid configuration"):
        self.key = key
        self.message = f"{message}: '{key}'"
        super().__init__(self.message)


class DataProcessingError(UtilityError):
    """Raised when data handling or transformation fails."""
    def __init__(self, data_type: str, details: str):
        self.data_type = data_type
        self.details = details
        super().__init__(f"Failed to process {data_type}: {details}")


class ValidationError(UtilityError):
    """Raised when input validation fails against defined rules."""
    def __init__(self, field: str, reason: str):
        self.field = field
        self.reason = reason
        super().__init__(f"Validation failed for '{field}': {reason}")
