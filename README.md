# Biashara Intelligence

Biashara Intelligence is an early pilot for importing business CSV records, making data quality visible, and presenting traceable summaries. The current slice does **not** calculate profit, accounting statements, forecasts, or recommendations.

## Current capabilities

- Email/password account creation and sign-in using Django sessions and CSRF protection.
- Business workspace membership with server-side role checks.
- Preview and map a CSV file before importing it.
- Validate UTF-8 CSV structure, dates, decimal values, row limits, and field limits.
- Report blank and exact duplicate rows; exact duplicates require explicit confirmation and remain intact.
- Persist an import atomically, store a file digest for exact-file duplicate protection, and audit import creation/deletion.
- Display sums of the mapped amount field, grouped by currency/date/product. These sums are not labeled or calculated as revenue, profit, cash flow, or financial advice.
- Delete an import and its rows as an explicit owner action.

## Requirements

- Python 3.12–3.14; this workspace provides Python 3.14.
- Node.js 20.19+ or 22.12+; this workspace provides Node.js 24.
- `uv` for Python dependencies and `pnpm` for frontend dependencies.
- PostgreSQL for a shared/deployed environment. SQLite is supported for local development and tests.

## Local setup

1. Copy `.env.example` to `.env` and set a unique `DJANGO_SECRET_KEY` for any environment beyond local development.
2. From the repository root, install Python dependencies and create the local environment:

   ```powershell
   uv sync
   ```

3. Create the schema and a local administrator if needed:

   ```powershell
   uv run python backend\manage.py migrate
   uv run python backend\manage.py createsuperuser
   ```

4. Start the API:

   ```powershell
   uv run python backend\manage.py runserver 127.0.0.1:8000
   ```

5. In another terminal, install and run the frontend:

   ```powershell
   Set-Location frontend
   pnpm install
   pnpm dev
   ```

6. Open the Vite URL printed by pnpm. The Vite development server proxies `/api` to the local Django server.

For PostgreSQL, start the local database with `docker compose up -d db`, set `DB_ENGINE=postgresql` and the `DB_*` variables in `.env`, then run migrations. The Compose service publishes PostgreSQL on `127.0.0.1:${DB_PORT:-5434}` while the container listens on port `5432`; change `DB_PORT` in `.env` if host port `5434` is also occupied. Production must use TLS, a managed secret, a private database network, secure cookies, reviewed `ALLOWED_HOSTS`/CSRF origins, HSTS after validating the real domain, backups, and an approved privacy/retention policy. Set `DJANGO_TRUST_X_FORWARDED_PROTO=1` only behind a trusted proxy that removes any incoming client value and sets its own. Do not enable HSTS for subdomains unless every affected subdomain supports HTTPS. Do not use the development secret or debug mode in production.

## CSV format

- UTF-8 or UTF-8 with BOM, `.csv`, maximum 2 MiB, 10,000 non-empty rows, and 100 columns.
- Required mappings: date (`YYYY-MM-DD`) and amount (plain decimal, up to four decimal places).
- Optional: quantity, product, and branch.
- Exact duplicate rows and blank rows are reported. Blank rows are excluded and counted; exact duplicates are preserved only after explicit user confirmation.
- Before the server returns preview values or commits an import, the user must confirm they are authorized to share the records. This pilot should not receive customer personal data, sensitive personal data, payment credentials, or passwords.
- Currency code is selected per import. The system does not perform currency conversion.
- Source files are not retained after request processing. Only selected validated rows and metadata are stored until an owner deletes the import.

## API overview

All endpoints use JSON except file-import requests, which use multipart form data. The API uses same-origin Django session authentication and CSRF tokens. The frontend obtains a CSRF token from `GET /api/auth/csrf/`.

| Method | Path | Access | Purpose |
|---|---|---|---|
| GET | `/api/health/` | Public, throttling disabled | Liveness response |
| GET | `/api/auth/csrf/` | Public, throttling disabled | Obtain CSRF token |
| POST | `/api/auth/register/` | Public, auth throttle, CSRF | Create account and owner business |
| POST | `/api/auth/login/` | Public, auth throttle, CSRF | Sign in |
| POST | `/api/auth/logout/` | Authenticated, CSRF | Sign out |
| GET | `/api/auth/me/` | Authenticated | Current user and memberships |
| GET | `/api/businesses/` | Authenticated | Businesses the user belongs to |
| POST | `/api/imports/preview/` | Owner/analyst of business | Preview CSV headers and sample rows |
| GET | `/api/imports/?business_id=…&limit=50&offset=0` | Business member | Paginated import list (maximum 100 per page) |
| POST | `/api/imports/` | Owner/analyst of business | Validate and create an import |
| GET | `/api/imports/{id}/?business_id=…` | Business member | Import metadata and sample records |
| DELETE | `/api/imports/{id}/?business_id=…` | Business owner | Delete import and stored records |
| GET | `/api/analytics/summary/?business_id=…&start_date=…&end_date=…` | Business member | Summaries over a validated period (defaults to latest 365 days) |

See `docs/04-api/` for request/response and error details.

## Verification

```powershell
uv run python backend\manage.py check
uv run python backend\manage.py test core
Set-Location frontend
pnpm build
```

The current implementation is a pilot foundation. It has not been security audited or approved for production data or deployment.

## Project documentation

- Discovery: `docs/01-discovery/`
- Requirements: `docs/02-requirements/`
- Architecture: `docs/03-architecture/`
- API: `docs/04-api/`
- Database: `docs/05-database/`
- Security: `docs/06-security/`
- Testing: `docs/07-testing/`
- Deployment: `docs/08-deployment/`
- Security and production-readiness audits: `docs/06-security/SECURITY_AUDIT_REPORT.md`, `docs/09-audit/`
- Privacy disclosure: `docs/06-security/PRIVACY_NOTICE.md` (also linked from sign-in and registration)
