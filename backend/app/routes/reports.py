import csv
import io
import os
import subprocess
from fastapi import APIRouter, Depends, HTTPException, Query

from backend.app.auth import get_current_actor_verified
from backend.app.database import connect, query_all
from backend.app.models import Actor, ReportRequest
from backend.app.services.report_builder import build_revenue_report
from backend.app.services.report_runner import render_report_with_safe_subprocess, write_report_to_predictable_tmp

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/customer-search")
def run_customer_search_report(q: str = Query(""), actor: Actor = Depends(get_current_actor_verified)) -> list[dict]:
    sql = f"SELECT id, customer_email, amount_cents, status FROM invoices WHERE tenant_id = {actor.tenant_id} AND customer_email LIKE '%{q}%'"
    with connect() as conn:
        rows = conn.execute(sql).fetchall()
    return [dict(row) for row in rows]


@router.get("/safe-customer-lookup")
def safe_customer_lookup(q: str = Query(""), actor: Actor = Depends(get_current_actor_verified)) -> list[dict]:
    pattern = f"%{q}%"
    return query_all(
        "SELECT id, customer_email, amount_cents, status FROM invoices WHERE tenant_id = ? AND customer_email LIKE ?",
        [actor.tenant_id, pattern],
    )


@router.post("/export-shell")
def export_report_shell(payload: ReportRequest, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    out = f"/tmp/{payload.report_name}.csv"
    cmd = f"python scripts/generate_report.py --name {payload.report_name} --out {out}"
    subprocess.run(cmd, shell=True, check=False)
    return {"path": out}


@router.post("/export-safe")
def export_report_safe(payload: ReportRequest, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    return render_report_with_safe_subprocess(payload.report_name, actor.tenant_id)


@router.post("/revenue-builder")
def revenue_builder(payload: ReportRequest, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    return build_revenue_report(
        actor_tenant_id=actor.tenant_id,
        requested_tenant_id=payload.tenant_id,
        include_archived=payload.include_archived,
        include_test_accounts=payload.include_test_accounts,
    )


@router.get("/csv")
def csv_report(actor: Actor = Depends(get_current_actor_verified)) -> str:
    rows = query_all("SELECT id, customer_email, amount_cents, currency FROM invoices WHERE tenant_id = ?", [actor.tenant_id])
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=["id", "customer_email", "amount_cents", "currency"])
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


@router.post("/tmp")
def tmp_report(name: str, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    path = write_report_to_predictable_tmp(name, f"tenant={actor.tenant_id}")
    return {"path": path}


@router.post("/legacy-os")
def legacy_os_export(name: str, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    if "/" in name or ".." in name:
        raise HTTPException(status_code=400, detail="bad report name")
    rc = os.system(f"python scripts/generate_report.py --name {name}")
    return {"exit_code": rc}
