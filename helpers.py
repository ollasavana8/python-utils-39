import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

def validate_payload(data: Any) -> Optional[Dict[str, Any]]:
    """Ensures input is a non-empty dictionary with required keys."""
    if not isinstance(data, dict):
        logger.error("Invalid input type: expected dict")
        return None
    
    required_keys = {"id", "payload"}
    if not required_keys.issubset(data.keys()):
        logger.error(f"Missing required keys: {required_keys - data.keys()}")
        return None

    if not data["id"] or not isinstance(data["payload"], (str, int)):
        logger.error("Malformed data values in payload")
        return None

    return data

def run_processing_loop(items: list) -> None:
    """Main loop with input validation integration."""
    for item in items:
        clean_data = validate_payload(item)
        if not clean_data:
            continue
        
        try:
            process_item(clean_data)
        except Exception as e:
            logger.exception(f"Processing failed for item {clean_data.get('id')}: {e}")

def process_item(data: Dict[str, Any]) -> None:
    """Placeholder for business logic."""
    logger.info(f"Processing record {data['id']}")