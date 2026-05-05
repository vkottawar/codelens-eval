from auth import validate_token


RATE_LIMIT = 100  # requests per window
_request_counts: dict[str, int] = {}


def handle_request(token: str, endpoint: str) -> dict:
    user = validate_token(token)
    if user is None:
        return {"error": "unauthorized", "code": 401}

    count = _request_counts.get(user, 0)
    if count >= RATE_LIMIT:
        return {"error": "rate_limit_exceeded", "code": 429}
    _request_counts[user] = count + 1

    return {"user": user, "endpoint": endpoint, "code": 200}


def reset_rate_limit(user_id: str) -> None:
    _request_counts.pop(user_id, None)
