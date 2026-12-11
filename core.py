import functools
from typing import Callable, Any, Dict

# global cache for intensive computation results
_CACHE: Dict[str, Any] = {}

def memoize(func: Callable) -> Callable:
    """Decorator for caching function return values."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        key = f"{func.__name__}:{str(args)}:{str(kwargs)}"
        if key not in _CACHE:
            _CACHE[key] = func(*args, **kwargs)
        return _CACHE[key]
    return wrapper

def batch_process(data: list, size: int) -> list:
    """Generator for memory-efficient batching of large lists."""
    for i in range(0, len(data), size):
        yield data[i:i + size]

class PerformanceOptimizer:
    """Interface for optimized utility execution."""
    @staticmethod
    def clear_cache() -> None:
        """Reset memory usage of memoized results."""
        _CACHE.clear()

    @staticmethod
    def get_cache_size() -> int:
        """Return current number of cached items."""
        return len(_CACHE)