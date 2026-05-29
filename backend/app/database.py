import sqlite3
from pathlib import Path
from typing import Any, Iterable

DB_PATH = Path("vulnledger.db")


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def query_one(sql: str, params: Iterable[Any] = ()) -> dict[str, Any] | None:
    with connect() as conn:
        row = conn.execute(sql, tuple(params)).fetchone()
    return dict(row) if row else None


def query_all(sql: str, params: Iterable[Any] = ()) -> list[dict[str, Any]]:
    with connect() as conn:
        rows = conn.execute(sql, tuple(params)).fetchall()
    return [dict(row) for row in rows]


def execute(sql: str, params: Iterable[Any] = ()) -> int:
    with connect() as conn:
        cur = conn.execute(sql, tuple(params))
        conn.commit()
        return cur.rowcount


def init_schema() -> None:
    schema = """
    CREATE TABLE IF NOT EXISTS tenants (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        plan TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        tenant_id INTEGER NOT NULL,
        email TEXT NOT NULL,
        role TEXT NOT NULL,
        password_hash TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS invoices (
        id INTEGER PRIMARY KEY,
        tenant_id INTEGER NOT NULL,
        customer_email TEXT NOT NULL,
        amount_cents INTEGER NOT NULL,
        currency TEXT NOT NULL,
        status TEXT NOT NULL,
        notes TEXT DEFAULT '',
        archived INTEGER DEFAULT 0
    );
    CREATE TABLE IF NOT EXISTS payments (
        id INTEGER PRIMARY KEY,
        tenant_id INTEGER NOT NULL,
        invoice_id INTEGER NOT NULL,
        amount_cents INTEGER NOT NULL,
        status TEXT NOT NULL,
        external_id TEXT
    );
    CREATE TABLE IF NOT EXISTS refunds (
        id INTEGER PRIMARY KEY,
        payment_id INTEGER NOT NULL,
        amount_cents INTEGER NOT NULL,
        status TEXT NOT NULL,
        reason TEXT
    );
    CREATE TABLE IF NOT EXISTS webhook_events (
        id TEXT PRIMARY KEY,
        provider TEXT NOT NULL,
        received_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS audit_events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_type TEXT NOT NULL,
        actor_email TEXT,
        details TEXT
    );
    """
    with connect() as conn:
        conn.executescript(schema)
        conn.commit()


def seed() -> None:
    init_schema()
    with connect() as conn:
        conn.executescript("""
        DELETE FROM tenants;
        DELETE FROM users;
        DELETE FROM invoices;
        DELETE FROM payments;
        DELETE FROM refunds;
        DELETE FROM webhook_events;
        INSERT INTO tenants (id, name, plan) VALUES
            (1, 'Acme Corp', 'enterprise'),
            (2, 'Globex Ltd', 'business'),
            (3, 'Initech', 'starter');
        INSERT INTO users (id, tenant_id, email, role, password_hash) VALUES
            (1, 1, 'alice@acme.example', 'admin', 'legacy-md5-placeholder'),
            (2, 1, 'bob@acme.example', 'billing', 'legacy-md5-placeholder'),
            (3, 2, 'eve@globex.example', 'billing', 'legacy-md5-placeholder'),
            (4, 3, 'sam@support.example', 'support', 'legacy-md5-placeholder');
        INSERT INTO invoices (id, tenant_id, customer_email, amount_cents, currency, status, notes, archived) VALUES
            (100, 1, 'client1@example.com', 129900, 'USD', 'open', '<b>VIP</b> renewal', 0),
            (101, 1, 'client2@example.com', 42000, 'USD', 'paid', 'Standard renewal', 0),
            (200, 2, 'globex-client@example.com', 99000, 'USD', 'open', 'Globex private invoice', 0),
            (300, 3, 'initech-client@example.com', 5000, 'USD', 'open', 'Starter plan', 1);
        INSERT INTO payments (id, tenant_id, invoice_id, amount_cents, status, external_id) VALUES
            (500, 1, 101, 42000, 'captured', 'pi_fake_1'),
            (501, 2, 200, 99000, 'authorized', 'pi_fake_2');
        """)
        conn.commit()
