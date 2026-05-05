import logging
import re

log = logging.getLogger(__name__)

EMAIL_RE = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")


def validate_email(email: str) -> bool:
    result = bool(EMAIL_RE.match(email))
    if not result:
        log.debug("Invalid email: %s", email)
    return result


def sanitize_input(value: str, max_len: int = 256) -> str:
    return value.strip()[:max_len]


def paginate(items: list, page: int, page_size: int = 20) -> list:
    start = page * page_size
    return items[start: start + page_size]
