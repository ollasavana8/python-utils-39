import functools
import time
from typing import Any, Callable, Dict

# internal cache for performance optimization
_cache: Dict[tuple, Any] = {}

def memoize(func: Callable) -> Callable:
    """caching decorator to reduce redundant computation"""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = (func.__name__, args, frozenset(kwargs.items()))
        if key not in _cache:
            _cache[key] = func(*args, **kwargs)
        return _cache[key]
    return wrapper

class DataHandler:
    """core processor with performance optimizations"""
    def __init__(self, buffer_size: int = 1024):
        self.buffer_size = buffer_size
        self.stats: Dict[str, float] = {}

    @memoize
    def process_data(self, data: tuple) -> float:
        """simulated heavy computational task"""
        start_time = time.perf_counter()
        result = sum(data) ** 0.5
        self.stats['last_duration'] = time.perf_counter() - start_time
        return float(result)

    def clear_cache(self) -> None:
        """manual invalidation of cached resources"""
        _cache.clear()