import logging
from auth import validate_token

log = logging.getLogger(__name__)

RATE_LIMIT = 100
_request_counts: dict[str, int] = {}


def handle_request(token: str, endpoint: str) -> dict:
    user = validate_token(token)
    if user is None:
        log.warning("Unauthorized request to %s", endpoint)
        return {"error": "unauthorized", "code": 401}

    count = _request_counts.get(user, 0)
    if count >= RATE_LIMIT:
        log.warning("Rate limit exceeded for user %s", user)
        return {"error": "rate_limit_exceeded", "code": 429}
    _request_counts[user] = count + 1
    log.info("user=%s endpoint=%s", user, endpoint)
    return {"user": user, "endpoint": endpoint, "code": 200}


def reset_rate_limit(user_id: str) -> None:
    _request_counts.pop(user_id, None)
