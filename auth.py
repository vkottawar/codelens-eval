import hashlib
import hmac
import time


SECRET_KEY = "dev-secret-change-in-prod"
TOKEN_TTL = 3600  # seconds


def generate_token(user_id: str) -> str:
    payload = f"{user_id}:{int(time.time())}"
    sig = hmac.new(SECRET_KEY.encode(), payload.encode(), hashlib.sha256).hexdigest()
    return f"{payload}:{sig}"


def validate_token(token: str) -> str | None:
    try:
        user_id, ts, sig = token.rsplit(":", 2)
    except ValueError:
        return None
    expected = hmac.new(SECRET_KEY.encode(), f"{user_id}:{ts}".encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        return None
    if time.time() - int(ts) > TOKEN_TTL:
        return None
    return user_id
