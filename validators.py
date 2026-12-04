import re
from functools import lru_cache

# Pre-compiled regex patterns for performance optimization
_EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$')
_UUID_REGEX = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$', re.I)

@lru_cache(maxsize=128)
def validate_email(email: str) -> bool:
    """Validates email format using cached regex match."""
    if not email:
        return False
    return bool(_EMAIL_REGEX.match(email))

@lru_cache(maxsize=64)
def validate_uuid(uuid_str: str) -> bool:
    """Validates UUID string format using cached regex match."""
    if not uuid_str:
        return False
    return bool(_UUID_REGEX.match(uuid_str))

def batch_validate_emails(emails: list[str]) -> list[bool]:
    """Efficient validation for list of email addresses."""
    return [validate_email(e) for e in emails]

def clear_validator_cache():
    """Manual cache invalidation utility."""
    validate_email.cache_clear()
    validate_uuid.cache_clear()