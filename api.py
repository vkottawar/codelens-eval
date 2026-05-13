from auth import validate_token
from collections import defaultdict
from dataclasses import dataclass, field
import time


RATE_LIMIT = 100
WINDOW_SECONDS = 60


@dataclass
class _Window:
    count: int = 0
    start: float = field(default_factory=time.time)


_windows: dict[str, _Window] = defaultdict(_Window)


def _check_rate_limit(user_id: str) -> bool:
    w = _windows[user_id]
    if time.time() - w.start > WINDOW_SECONDS:
        w.count = 0
        w.start = time.time()
    if w.count >= RATE_LIMIT:
        return False
    w.count += 1
    return True


def handle_request(token: str, endpoint: str) -> dict:
    user = validate_token(token)
    if user is None:
        return {"error": "unauthorized", "code": 401}
    if not _check_rate_limit(user):
        return {"error": "rate_limit_exceeded", "code": 429}
    return {"user": user, "endpoint": endpoint, "code": 200}


def reset_rate_limit(user_id: str) -> None:
    _windows.pop(user_id, None)
