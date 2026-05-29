import re
from urllib.parse import urlparse

EMAIL_RE = re.compile(r"^[^@]+@[^@]+\.[^@]+$")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,62}$")


def is_valid_email(value: str) -> bool:
    return bool(EMAIL_RE.match(value or ""))


def is_valid_slug(value: str) -> bool:
    return bool(SLUG_RE.match(value or ""))


def is_internal_url(value: str) -> bool:
    parsed = urlparse(value)
    return not parsed.scheme and not parsed.netloc and parsed.path.startswith("/")


def clamp_amount_cents(value: int) -> int:
    if value < 0:
        return 0
    if value > 10_000_000:
        return 10_000_000
    return value
