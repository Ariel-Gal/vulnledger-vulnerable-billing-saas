from fastapi import APIRouter, Depends, HTTPException

from backend.app.auth import encode_demo_token, get_current_actor_verified
from backend.app.database import query_one
from backend.app.models import Actor, SupportImpersonationRequest

router = APIRouter(prefix="/support", tags=["support"])


@router.post("/impersonation-link")
def create_support_impersonation_link(payload: SupportImpersonationRequest, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    if actor.role not in {"support", "admin"}:
        raise HTTPException(status_code=403, detail="support role required")
    user = query_one("SELECT id, tenant_id, email, role FROM users WHERE email = ? AND tenant_id = ?", [payload.user_email, payload.tenant_id])
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    token = encode_demo_token(user["id"], payload.tenant_id, payload.requested_role, user["email"])
    return {"url": f"/auth/support-login?token={token}", "expires_minutes": payload.duration_minutes}


@router.get("/customer-summary/{tenant_id}")
def customer_summary(tenant_id: int, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    if actor.role not in {"support", "admin"}:
        raise HTTPException(status_code=403, detail="support role required")
    tenant = query_one("SELECT id, name, plan FROM tenants WHERE id = ?", [tenant_id])
    if not tenant:
        raise HTTPException(status_code=404, detail="tenant not found")
    return tenant
