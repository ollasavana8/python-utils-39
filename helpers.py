from typing import Any, Dict, List, Union, Optional

def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """Flatten nested dictionary keys using a separator."""
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def chunk_list(data: List[Any], size: int) -> List[List[Any]]:
    """Split a list into smaller chunks of a fixed size."""
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [data[i:i + size] for i in range(0, len(data), size)]

def safe_get(data: Dict, path: str, default: Any = None) -> Any:
    """Access nested dictionary values using dot notation."""
    keys = path.split('.')
    current = data
    try:
        for key in keys:
            current = current[key]
        return current
    except (KeyError, TypeError):
        return default

def sanitize_strings(data: Union[str, List[str], Dict[str, str]]) -> Any:
    """Strip whitespace from strings within data structures."""
    if isinstance(data, str):
        return data.strip()
    elif isinstance(data, list):
        return [sanitize_strings(i) for i in data]
    elif isinstance(data, dict):
        return {k: sanitize_strings(v) for k, v in data.items()}
    return data