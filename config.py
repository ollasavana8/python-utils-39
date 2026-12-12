import os
from typing import Any, Dict

class ConfigLoader:
    """Utility for loading and validating application environment configurations."""

    DEFAULT_ENV_FILE = ".env"

    def __init__(self, overrides: Dict[str, Any] = None):
        self.config = overrides or {}

    def get(self, key: str, default: Any = None) -> Any:
        """Retrieve value from config dictionary or environment variable."""
        return self.config.get(key, os.getenv(key, default))

    def load_defaults(self) -> None:
        """Initialization of standard default system settings."""
        defaults = {
            "LOG_LEVEL": "INFO",
            "MAX_RETRIES": 3,
            "TIMEOUT": 30
        }
        for key, value in defaults.items():
            if key not in self.config:
                self.config[key] = value

    def validate(self, required_keys: list) -> bool:
        """Verify all mandatory configuration parameters exist."""
        return all(key in self.config or os.getenv(key) for key in required_keys)

config_manager = ConfigLoader()
config_manager.load_defaults()