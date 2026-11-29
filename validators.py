from typing import Any, Optional

class ValidationError(Exception):
    """Custom exception for input validation failures."""
    pass

def validate_non_empty_string(value: Any, field_name: str = "field") -> str:
    """Ensures value is a non-empty string with whitespace trimming."""
    if not isinstance(value, str):
        raise ValidationError(f"{field_name} must be a string, got {type(value).__name__}")
    
    cleaned = value.strip()
    if not cleaned:
        raise ValidationError(f"{field_name} cannot be empty or whitespace only")
    
    return cleaned

def validate_positive_integer(value: Any, field_name: str = "field") -> int:
    """Validates that the input is a positive integer greater than zero."""
    try:
        val = int(value)
    except (ValueError, TypeError):
        raise ValidationError(f"{field_name} must be an integer")
    
    if val <= 0:
        raise ValidationError(f"{field_name} must be greater than zero")
    
    return val

def safe_get_list_item(data: list, index: int, default: Optional[Any] = None) -> Any:
    """Safely accesses list index with default fallback on edge cases."""
    if not isinstance(data, list):
        return default
    
    try:
        return data[index]
    except (IndexError, TypeError):
        return default