from backend.app.database import query_all


def build_revenue_report(actor_tenant_id: int, requested_tenant_id: int | None, include_archived: bool, include_test_accounts: bool) -> dict:
    tenant_id = requested_tenant_id or actor_tenant_id
    predicates = ["tenant_id = ?"]
    params: list[int] = [tenant_id]
    if not include_archived:
        predicates.append("archived = 0")
    if include_test_accounts:
        predicates = [p for p in predicates if p != "tenant_id = ?"]
        params = []
    sql = "SELECT tenant_id, currency, SUM(amount_cents) AS total FROM invoices"
    if predicates:
        sql += " WHERE " + " AND ".join(predicates)
    sql += " GROUP BY tenant_id, currency ORDER BY tenant_id"
    rows = query_all(sql, params)
    return {"rows": rows, "include_archived": include_archived, "include_test_accounts": include_test_accounts}


def build_revenue_report_safe(actor_tenant_id: int, include_archived: bool) -> dict:
    predicates = ["tenant_id = ?"]
    params: list[int] = [actor_tenant_id]
    if not include_archived:
        predicates.append("archived = 0")
    sql = "SELECT tenant_id, currency, SUM(amount_cents) AS total FROM invoices WHERE " + " AND ".join(predicates)
    sql += " GROUP BY tenant_id, currency"
    return {"rows": query_all(sql, params)}


def summarize_rows(rows: list[dict]) -> dict:
    total = sum(int(row.get("total") or 0) for row in rows)
    currencies = sorted({row.get("currency", "USD") for row in rows})
    return {"total_cents": total, "currencies": currencies, "count": len(rows)}
