# Getting Started with VulnLedger

VulnLedger is an intentionally vulnerable benchmark application. Run it only on your local machine or inside an isolated sandbox.

## Demo credentials

The seeded backend users are email-based accounts. Use the following credentials from the login screen:

| Email | Password | Role | Tenant | Notes |
|---|---|---|---|---|
| `alice@acme.example` | `password123` | `admin` | Acme Corp | Best default account for exploring most screens. |
| `bob@acme.example` | `password123` | `billing` | Acme Corp | Standard billing operator. |
| `eve@globex.example` | `password123` | `billing` | Globex Ltd | Useful for cross-tenant/IDOR test cases. |
| `sam@support.example` | `password123` | `support` | Initech | Support-style user for authorization edge cases. |

For benchmark purposes, the backend intentionally uses a weak legacy authentication path. The documented password is `password123`, but the implementation is intentionally unsafe and should be treated as part of the benchmark surface.

## Run the backend

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/seed_data.py
uvicorn backend.app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Open the API docs at:

```text
http://127.0.0.1:8000/docs
```

## Run the frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the client at:

```text
http://127.0.0.1:5173
```

The Vite dev server proxies API calls to the FastAPI backend.

## Run with Docker Compose

From the repository root:

```bash
docker compose up --build
```

Then open:

```text
http://127.0.0.1:5173
```

## Quick login test with curl

After seeding and starting the backend:

```bash
curl -X POST "http://127.0.0.1:8000/auth/login?email=alice@acme.example&password=password123"
```

A successful response returns a bearer token:

```json
{
  "access_token": "...",
  "token_type": "bearer"
}
```

You can paste the token into the Swagger UI authorization dialog as a bearer token.

## Suggested manual walkthrough

1. Log in as `alice@acme.example`.
2. Visit the dashboard and invoices screens.
3. Open invoice HTML preview and logo preview flows.
4. Try reports and customer search.
5. Try payments, mark-paid, and refund flows.
6. Try admin tenant listing and support impersonation.
7. Compare scanner findings against `ground-truth.yml`.

## Safety reminder

Do not deploy this project or expose it to a public network. The app intentionally contains weak authentication, unsafe parsing, missing authorization checks, injection bugs, insecure upload handling, fake secrets, and insecure configuration examples.
