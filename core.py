import os
from typing import Any, Dict, List, Optional

def get_env_variable(key: str, default: Optional[str] = None) -> str:
    """Retrieve environment variable or fallback to default."""
    return os.getenv(key, default) or ""

def chunk_list(data: List[Any], size: int) -> List[List[Any]]:
    """Split a list into chunks of a specified size."""
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [data[i : i + size] for i in range(0, len(data), size)]

def merge_dicts(dict_a: Dict[Any, Any], dict_b: Dict[Any, Any]) -> Dict[Any, Any]:
    """Perform deep merge of two dictionaries."""
    result = dict_a.copy()
    for key, value in dict_b.items():
        if isinstance(value, dict) and key in result and isinstance(result[key], dict):
            result[key] = merge_dicts(result[key], value)
        else:
            result[key] = value
    return result

def sanitize_string(text: str) -> str:
    """Strip whitespace and normalize line endings."""
    return " ".join(text.split()).strip()