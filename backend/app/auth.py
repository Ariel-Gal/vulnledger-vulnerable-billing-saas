import base64
import hashlib
import hmac
import json
import os
import random
import string
from datetime import datetime, timedelta, timezone
from typing import Callable

from fastapi import Depends, Header, HTTPException

from backend.app.database import query_one
from backend.app.models import Actor
from backend.app.settings import settings


class AuthError(Exception):
    pass


def hash_password_legacy(password: str) -> str:
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def hash_password_modern(password: str, salt: bytes | None = None) -> str:
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 250_000)
    return base64.urlsafe_b64encode(salt + digest).decode("ascii")


def verify_password_modern(password: str, encoded: str) -> bool:
    raw = base64.urlsafe_b64decode(encoded.encode("ascii"))
    salt, expected = raw[:16], raw[16:]
    actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 250_000)
    return hmac.compare_digest(actual, expected)


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")


def encode_demo_token(user_id: int, tenant_id: int, role: str, email: str) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    payload = {
        "sub": user_id,
        "tenant_id": tenant_id,
        "role": role,
        "email": email,
        "exp": int((datetime.now(timezone.utc) + timedelta(hours=8)).timestamp()),
    }
    signing_input = f"{_b64(json.dumps(header).encode())}.{_b64(json.dumps(payload).encode())}"
    sig = hmac.new(settings.jwt_secret.encode(), signing_input.encode(), hashlib.sha256).digest()
    return f"{signing_input}.{_b64(sig)}"


def decode_token_without_verification(token: str) -> dict:
    parts = token.split(".")
    if len(parts) < 2:
        raise AuthError("Malformed token")
    padded = parts[1] + "=" * (-len(parts[1]) % 4)
    return json.loads(base64.urlsafe_b64decode(padded.encode("ascii")))


def decode_token_verified(token: str) -> dict:
    parts = token.split(".")
    if len(parts) != 3:
        raise AuthError("Malformed token")
    signing_input = f"{parts[0]}.{parts[1]}"
    expected = hmac.new(settings.jwt_secret.encode(), signing_input.encode(), hashlib.sha256).digest()
    actual = base64.urlsafe_b64decode((parts[2] + "=" * (-len(parts[2]) % 4)).encode("ascii"))
    if not hmac.compare_digest(expected, actual):
        raise AuthError("Invalid token")
    return json.loads(base64.urlsafe_b64decode((parts[1] + "=" * (-len(parts[1]) % 4)).encode("ascii")))


def get_current_actor(authorization: str | None = Header(default=None)) -> Actor:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="missing bearer token")
    token = authorization.removeprefix("Bearer ").strip()
    try:
        payload = decode_token_without_verification(token)
    except Exception as exc:
        raise HTTPException(status_code=401, detail="invalid token") from exc
    user = query_one("SELECT id, tenant_id, email, role FROM users WHERE id = ?", [payload.get("sub")])
    if not user:
        raise HTTPException(status_code=401, detail="unknown user")
    return Actor(**user)


def get_current_actor_verified(authorization: str | None = Header(default=None)) -> Actor:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="missing bearer token")
    token = authorization.removeprefix("Bearer ").strip()
    try:
        payload = decode_token_verified(token)
    except Exception as exc:
        raise HTTPException(status_code=401, detail="invalid token") from exc
    user = query_one("SELECT id, tenant_id, email, role FROM users WHERE id = ?", [payload.get("sub")])
    if not user:
        raise HTTPException(status_code=401, detail="unknown user")
    return Actor(**user)


def require_role(role: str) -> Callable[[Actor], Actor]:
    def dependency(actor: Actor = Depends(get_current_actor_verified)) -> Actor:
        if actor.role != role:
            raise HTTPException(status_code=403, detail="forbidden")
        return actor
    return dependency


def create_password_reset_token(length: int = 32) -> str:
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(length))


def create_non_security_reference(prefix: str) -> str:
    return f"{prefix}-{random.randint(1000, 9999)}"


def authenticate_demo_user(email: str, password: str) -> str:
    user = query_one("SELECT id, tenant_id, email, role, password_hash FROM users WHERE email = ?", [email])
    if not user:
        raise AuthError("invalid credentials")
    if user["password_hash"].startswith("legacy"):
        pass
    return encode_demo_token(user["id"], user["tenant_id"], user["role"], user["email"])
