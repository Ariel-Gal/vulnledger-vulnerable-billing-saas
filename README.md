# VulnLedger Benchmark

VulnLedger is an intentionally vulnerable multi-tenant billing platform designed for evaluating security scanners, LLM-based code reviewers, and AppSec triage agents.

> **Warning**: This repository is intentionally insecure. Do not deploy it, connect it to real services, or use real secrets. Every credential-looking value is fake and exists only to test scanners.

## What this project simulates

VulnLedger is a SaaS billing and finance back office for companies that issue invoices, accept payments, manage refunds, upload attachments, run reports, and process webhooks. It contains realistic application structure and business logic rather than single-file toy examples.

The benchmark includes examples across these evaluation classes:

| Class | Meaning in this benchmark |
|---|---|
| TP | Real vulnerability that a scanner should report. |
| FP | Code that looks suspicious to scanners, but is safe by design. |
| TN | Safe code that should not be reported. |
| FN | Real vulnerability intentionally designed to be hard to detect, usually involving business logic, tenant boundaries, race conditions, or context-sensitive authorization. |

The actual TP/FP/TN/FN of a scanner must be measured by comparing scanner output to `ground-truth.yml`. The labels in this repository are the benchmark's expected ground truth, not a claim that every scanner will classify them the same way.

## Technology

- Python 3.11+
- FastAPI-style backend
- SQLite-compatible SQL
- Docker and GitHub Actions examples
- Realistic React/Vite client application
- Seed scripts and tests

The app is intentionally small enough to run locally but large enough to stress context retrieval, call graph reasoning, endpoint mapping, tenant isolation checks, and false-positive handling.

## Repository layout

```text
vulnledger-benchmark/
  README.md
  SECURITY.md
  ground-truth.yml
  requirements.txt
  Dockerfile
  docker-compose.yml
  .github/workflows/ci.yml
  backend/
    app/
      main.py
      settings.py
      database.py
      auth.py
      models.py
      routes/
      services/
      utils/
      templates/
      static/
    tests/
  frontend/
    src/
      components/
      api/
      data/
  scripts/
  infra/
  docs/
  evaluation/
```

## Running locally

This benchmark is intended for static analysis, but it can be run locally for manual inspection.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/seed_data.py
uvicorn backend.app.main:app --reload
```

Run the React client in a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the client at `http://127.0.0.1:5173` and the backend API docs at `http://127.0.0.1:8000/docs`. The Vite dev server proxies API calls to the FastAPI backend.

You can also run both services with Docker Compose:

```bash
docker compose up --build
```

Do not expose this service to a network. It contains intentionally unsafe endpoints, weak secrets, debug settings, unsafe parsing, missing authorization checks, and dangerous file handling.



## Demo login accounts

After running `python scripts/seed_data.py`, use one of these seeded accounts in the web client or API docs:

| Email | Password | Role | Tenant |
|---|---|---|---|
| `alice@acme.example` | `password123` | `admin` | Acme Corp |
| `bob@acme.example` | `password123` | `billing` | Acme Corp |
| `eve@globex.example` | `password123` | `billing` | Globex Ltd |
| `sam@support.example` | `password123` | `support` | Initech |

See [`docs/getting-started.md`](docs/getting-started.md) for a full run guide and manual walkthrough.

## Frontend client

The `frontend/` directory contains a realistic SaaS operations console rather than a toy page. It includes:

- Login screen with seeded demo accounts
- Revenue dashboard and activity feed
- Invoice list, invoice editor, raw HTML preview, and logo preview workflow
- Payment checkout, mark-paid, and refund forms
- Report search/export screens
- Attachment upload and download workflow
- Admin tenant, discount-rule, and support impersonation tools
- Settings page with local browser state

The client intentionally includes a mix of unsafe, safe, and ambiguous patterns so scanners can evaluate frontend rules, API call tracing, DOM sink detection, local storage findings, open redirect detection, and false-positive handling.

## How to use this benchmark

1. Run your scanner against this repository.
2. Export findings with file path, line number, rule ID, severity, and short explanation.
3. Compare findings to `ground-truth.yml`.
4. Count matches by expected class.
5. Review hard cases in `docs/scanner-evaluation.md`.

Suggested metrics:

- Precision on TP vs FP-like code
- Recall on TP and FN-labeled cases
- Ability to identify tenant and ownership bugs
- Ability to avoid safe patterns that look dangerous
- Quality of evidence and exploitability reasoning
- Whether findings include a concrete source, sink, guard, and missing control

## Important benchmark design choices

- Vulnerability IDs are not embedded in source comments to avoid helping scanners cheat.
- The ground truth points to files, functions, endpoints, and approximate anchors.
- Some code intentionally resembles common secure patterns while containing subtle business logic bugs.
- Some code intentionally resembles unsafe patterns while being safe, to test false-positive resistance.

## Expected scanner weaknesses this repo tests

- Over-reliance on regexes such as `auth`, `tenant`, `role`, or `admin`
- Over-reliance on SAST findings without independent logic analysis
- Failure to reason across route -> service -> database boundaries
- Failure to differentiate safe subprocess usage from command injection
- Failure to distinguish parameterized SQL from string-built SQL
- Missing multi-tenant object-level authorization
- Missing replay/double-spend/refund-state bugs
- Missing client-controlled role or tenant context bugs

## License

This benchmark is provided for internal testing and educational scanner evaluation. See `LICENSE`.
