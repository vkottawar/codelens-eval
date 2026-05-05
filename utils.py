import re


EMAIL_RE = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
USERNAME_RE = re.compile(r"^[a-zA-Z0-9_]{3,32}$")


def validate_email(email: str) -> bool:
    return bool(EMAIL_RE.match(email))


def validate_username(username: str) -> bool:
    return bool(USERNAME_RE.match(username))


def sanitize_input(value: str, max_len: int = 256) -> str:
    return value.strip()[:max_len]


def paginate(items: list, page: int, page_size: int = 20) -> list:
    if page < 0:
        raise ValueError("page must be >= 0")
    start = page * page_size
    return items[start: start + page_size]
