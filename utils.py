import re


EMAIL_RE = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")


def validate_email(email: str) -> bool:
    return bool(EMAIL_RE.match(email))


def sanitize_input(value: str, max_len: int = 256) -> str:
    return value.strip()[:max_len]


def paginate(items: list, page: int, page_size: int = 20) -> list:
    start = page * page_size
    return items[start: start + page_size]


def format_error(code: int, msg: str) -> dict:
    return {"error": msg, "code": code}
