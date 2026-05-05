import hashlib
import hmac
import time


SECRET_KEY = "dev-secret-change-in-prod"
TOKEN_TTL = 3600


def generate_token(user_id):
    payload = f"{user_id}:{int(time.time())}"
    sig = hmac.new(SECRET_KEY.encode(), payload.encode(), hashlib.sha256).hexdigest()
    return f"{payload}:{sig}"


def validate_token(token):
    parts = token.split(":")
    user_id = parts[0]
    ts = parts[1]
    sig = parts[2]
    expected = hmac.new(SECRET_KEY.encode(), f"{user_id}:{ts}".encode(), hashlib.sha256).hexdigest()
    if sig != expected:
        return None
    if time.time() - int(ts) > TOKEN_TTL:
        return None
    return user_id


def refresh_token(token):
    user_id = validate_token(token)
    return generate_token(user_id)
