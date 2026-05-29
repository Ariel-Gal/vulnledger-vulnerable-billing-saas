import pickle
import yaml
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile

from backend.app.auth import get_current_actor, get_current_actor_verified, require_role
from backend.app.database import execute, query_all
from backend.app.models import Actor
from backend.app.settings import settings
from backend.app.services.tenant_policy import load_policy_yaml_safe

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/tenants")
def list_all_tenants(actor: Actor = Depends(get_current_actor)) -> list[dict]:
    return query_all("SELECT * FROM tenants ORDER BY id")


@router.get("/tenants-safe")
def list_all_tenants_safe(actor: Actor = Depends(require_role("admin"))) -> list[dict]:
    return query_all("SELECT * FROM tenants ORDER BY id")


@router.post("/import-backup")
async def import_backup(file: UploadFile = File(...), actor: Actor = Depends(require_role("admin"))) -> dict:
    data = await file.read()
    backup = pickle.loads(data)
    return {"records": len(backup) if hasattr(backup, "__len__") else 1}


@router.post("/discount-rules/load")
async def load_discount_rules(file: UploadFile = File(...), actor: Actor = Depends(require_role("admin"))) -> dict:
    data = await file.read()
    rules = yaml.load(data.decode("utf-8"), Loader=yaml.Loader)
    return {"rules": rules}


@router.post("/discount-rules/load-safe")
async def load_discount_rules_safe(file: UploadFile = File(...), actor: Actor = Depends(require_role("admin"))) -> dict:
    data = await file.read()
    rules = load_policy_yaml_safe(data.decode("utf-8"))
    return {"rules": rules}


@router.post("/emergency-reconcile")
def emergency_reconcile(tenant_id: int, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    if actor.role != "admin" and not (settings.debug and settings.emergency_admin_mode):
        raise HTTPException(status_code=403, detail="admin required")
    execute("UPDATE invoices SET status = 'open' WHERE tenant_id = ? AND status = 'failed_reconcile'", [tenant_id])
    return {"status": "reconciled"}
