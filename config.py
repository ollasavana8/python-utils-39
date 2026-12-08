import json
import os
from typing import Any, Dict

class ConfigLoader:
    """Handles loading of application settings from JSON files."""

    def __init__(self, default_config: Dict[str, Any] = None):
        self.defaults = default_config or {}

    def load(self, filepath: str) -> Dict[str, Any]:
        """Reads configuration from a file, merging with defaults."""
        config = self.defaults.copy()

        if os.path.exists(filepath):
            try:
                with open(filepath, 'r') as f:
                    file_data = json.load(f)
                    config.update(file_data)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Configuration error: {e}")
        
        return config

def get_config(filepath: str, defaults: Dict[str, Any] = None) -> Dict[str, Any]:
    """Utility shortcut for standard configuration loading."""
    loader = ConfigLoader(defaults)
    return loader.load(filepath)