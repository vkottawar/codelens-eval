import hashlib
import hmac
import logging
import time

log = logging.getLogger(__name__)

SECRET_KEY = "dev-secret-change-in-prod"
TOKEN_TTL = 3600


def generate_token(user_id: str) -> str:
    payload = f"{user_id}:{int(time.time())}"
    sig = hmac.new(SECRET_KEY.encode(), payload.encode(), hashlib.sha256).hexdigest()
    log.debug("Generated token for user %s", user_id)
    return f"{payload}:{sig}"


def validate_token(token: str) -> str | None:
    try:
        user_id, ts, sig = token.rsplit(":", 2)
    except ValueError:
        log.warning("Malformed token received")
        return None
    expected = hmac.new(SECRET_KEY.encode(), f"{user_id}:{ts}".encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        log.warning("Invalid signature for user %s", user_id)
        return None
    if time.time() - int(ts) > TOKEN_TTL:
        log.info("Expired token for user %s", user_id)
        return None
    return user_id
