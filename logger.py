import sys
import logging
from typing import Optional, Any

class SafeLogger:
    def __init__(self, name: str, level: int = logging.INFO) -> None:
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        if not self.logger.handlers:
            handler = logging.StreamHandler(sys.stdout)
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def log(self, message: str, context: Optional[dict] = None) -> None:
        try:
            if context:
                formatted_msg = f"{message} | Context: {context}"
            else:
                formatted_msg = message
            self.logger.info(formatted_msg)
        except Exception as err:
            sys.stderr.write(f"Logging failure encountered: {err}\n")

    def error(self, err: Exception, extra_data: Any = None) -> None:
        try:
            error_type = type(err).__name__
            error_msg = str(err)
            payload = {"error": error_type, "details": error_msg, "extra": extra_data}
            self.logger.error(f"Exception caught: {payload}")
        except Exception as fallback_err:
            sys.stderr.write(f"Critical logging error: {fallback_err} originating from {err}\n")

_default_logger = SafeLogger('python-utils-39')

def get_logger(name: str) -> SafeLogger:
    return SafeLogger(name)
