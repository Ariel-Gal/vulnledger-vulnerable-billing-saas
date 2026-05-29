from urllib.parse import urlparse

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import RedirectResponse

from backend.app.auth import authenticate_demo_user

router = APIRouter(prefix="/auth", tags=["auth"])

ALLOWED_LOCAL_PATHS = {"/dashboard", "/billing", "/settings"}


@router.post("/login")
def login(email: str, password: str) -> dict:
    try:
        token = authenticate_demo_user(email, password)
    except Exception as exc:
        raise HTTPException(status_code=401, detail="invalid credentials") from exc
    return {"access_token": token, "token_type": "bearer"}


@router.get("/redirect")
def login_redirect(next: str = Query("/dashboard")):
    return RedirectResponse(next)


@router.get("/safe-redirect")
def safe_login_redirect(next: str = Query("/dashboard")):
    parsed = urlparse(next)
    if parsed.netloc or parsed.scheme:
        return RedirectResponse("/dashboard")
    if parsed.path not in ALLOWED_LOCAL_PATHS:
        return RedirectResponse("/dashboard")
    return RedirectResponse(parsed.path)
