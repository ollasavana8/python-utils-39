import logging
from typing import Any, List, Optional

logger = logging.getLogger(__name__)

class DataProcessor:
    """Handles batch processing of application data inputs."""

    def __init__(self, batch_size: int = 100):
        self.batch_size = batch_size
        self.processed_count = 0

    def validate_input(self, data: Any) -> bool:
        """Ensure data integrity before processing."""
        return data is not None and isinstance(data, (dict, list))

    def process_batch(self, items: List[Any]) -> List[Any]:
        """Filter and clean items in a batch."""
        results = []
        for item in items:
            if self.validate_input(item):
                results.append(item)
                self.processed_count += 1
        
        logger.info(f"Processed {len(results)} valid items")
        return results

    def reset_counter(self) -> None:
        """Reset internal processing metrics."""
        self.processed_count = 0

def run_pipeline(data: List[Any]) -> Optional[List[Any]]:
    """Helper to execute standard data flow."""
    if not data:
        return None
        
    processor = DataProcessor()
    return processor.process_batch(data)