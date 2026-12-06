import collections.abc
from typing import Any, Dict, List, Union

def deep_flatten(items: Iterable) -> List[Any]:
    """Recursively flatten a nested list or tuple structure."""
    result = []
    for item in items:
        if isinstance(item, (list, tuple)):
            result.extend(deep_flatten(item))
        else:
            result.append(item)
    return result

def sanitize_dict(data: Dict[str, Any], keys_to_remove: List[str]) -> Dict[str, Any]:
    """Remove sensitive keys from a dictionary."""
    return {k: v for k, v in data.items() if k not in keys_to_remove}

def chunk_list(data: List[Any], size: int) -> List[List[Any]]:
    """Split a list into chunks of a specific size."""
    if size <= 0:
        raise ValueError("Chunk size must be greater than zero.")
    return [data[i:i + size] for i in range(0, len(data), size)]

def merge_dicts(dict_a: Dict[Any, Any], dict_b: Dict[Any, Any]) -> Dict[Any, Any]:
    """Merge two dictionaries recursively."""
    for key, value in dict_b.items():
        if isinstance(value, collections.abc.Mapping):
            dict_a[key] = merge_dicts(dict_a.get(key, {}), value)
        else:
            dict_a[key] = value
    return dict_a