import subprocess
from pathlib import Path

ALLOWED_REPORTS = {"invoices", "payments", "refunds", "tenants"}


def render_report_with_safe_subprocess(report_name: str, tenant_id: int) -> dict:
    if report_name not in ALLOWED_REPORTS:
        raise ValueError("unsupported report")
    out = Path("/tmp") / f"vulnledger-{tenant_id}-{report_name}.csv"
    result = subprocess.run(
        ["python", "scripts/generate_report.py", "--name", report_name, "--tenant-id", str(tenant_id), "--out", str(out)],
        check=False,
        capture_output=True,
        text=True,
    )
    return {"path": str(out), "exit_code": result.returncode, "stderr": result.stderr[-200:]}


def write_report_to_predictable_tmp(name: str, content: str) -> str:
    path = Path("/tmp") / f"{name}.txt"
    path.write_text(content, encoding="utf-8")
    return str(path)


def build_static_monthly_report(tenant_id: int) -> str:
    lines = ["month,total", "2026-01,1000", "2026-02,1400", f"tenant,{tenant_id}"]
    return "\n".join(lines)


def validate_report_name(name: str) -> str:
    if name not in ALLOWED_REPORTS:
        raise ValueError("unsupported report")
    return name
