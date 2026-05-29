# VulnLedger Client

This is the React/Vite client for the VulnLedger benchmark. It is intentionally realistic and intentionally unsafe in selected places so scanners can evaluate frontend and full-stack security reasoning.

## Run

```bash
npm install
npm run dev
```

The client runs on `http://127.0.0.1:5173` and expects the FastAPI backend on `http://127.0.0.1:8000`.

## Demo users

Use any seeded backend account from the login screen:

| Email | Password | Role | Tenant |
|---|---|---|---|
| `alice@acme.example` | `password123` | `admin` | Acme Corp |
| `bob@acme.example` | `password123` | `billing` | Acme Corp |
| `eve@globex.example` | `password123` | `billing` | Globex Ltd |
| `sam@support.example` | `password123` | `support` | Initech |

See `../docs/getting-started.md` for the full backend + frontend guide.

## Security note

Do not deploy this client. It is part of an intentionally vulnerable benchmark and contains patterns that are unsafe by design.
