from typing import Any, Iterable, Optional, TypeVar

T = TypeVar('T')

def chunk_list(items: Iterable[T], size: int) -> list[list[T]]:
    """Split an iterable into smaller chunks of a fixed size."""
    if size <= 0:
        raise ValueError("Chunk size must be a positive integer")
    
    result: list[list[T]] = []
    current_chunk: list[T] = []
    
    for item in items:
        current_chunk.append(item)
        if len(current_chunk) == size:
            result.append(current_chunk)
            current_chunk = []
            
    if current_chunk:
        result.append(current_chunk)
    return result

def safe_get(data: dict[Any, Any], keys: list[str], default: Optional[Any] = None) -> Any:
    """Traverse a dictionary safely using a list of keys."""
    current = data
    try:
        for key in keys:
            current = current[key]
        return current
    except (KeyError, TypeError):
        return default

def format_bytes(size: int) -> str:
    """Convert bytes into a human-readable string representation."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} PB"