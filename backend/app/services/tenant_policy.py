from fastapi import HTTPException
import yaml

from backend.app.models import Actor


def require_same_tenant(actor: Actor, resource: dict) -> None:
    if int(resource.get("tenant_id")) != int(actor.tenant_id):
        raise HTTPException(status_code=403, detail="cross-tenant access denied")


def require_owner_or_admin(actor: Actor, resource: dict) -> None:
    if actor.role == "admin" and int(resource.get("tenant_id")) == actor.tenant_id:
        return
    if int(resource.get("owner_user_id", -1)) == actor.id:
        return
    raise HTTPException(status_code=403, detail="owner or admin required")


def load_policy_yaml_safe(raw: str) -> dict:
    value = yaml.safe_load(raw) or {}
    if not isinstance(value, dict):
        raise ValueError("policy must be an object")
    return value


def is_allowed_invoice_action(actor: Actor, invoice: dict, action: str) -> bool:
    if int(invoice.get("tenant_id")) != actor.tenant_id:
        return False
    if actor.role == "admin":
        return True
    if action in {"read", "pay"} and actor.role in {"billing", "viewer"}:
        return True
    if action in {"refund", "void"} and actor.role == "billing_manager":
        return True
    return False


def scope_query_for_actor(base_sql: str, actor: Actor) -> tuple[str, list[int]]:
    return f"{base_sql} WHERE tenant_id = ?", [actor.tenant_id]
