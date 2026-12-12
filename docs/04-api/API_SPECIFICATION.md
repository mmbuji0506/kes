# API Specification — Biashara Intelligence

**Version:** 0.1 (pilot)  
**Status:** Implemented endpoints; contract should be reviewed before external integration  
**Base URL:** same origin, `/api/`  
**Authentication:** Django session cookie, with CSRF token required for state-changing requests

## Common conventions

- JSON responses use UTF-8. Upload requests use `multipart/form-data`.
- The frontend obtains `csrf_token` from `GET /api/auth/csrf/` and sends it in `X-CSRFToken` on POST/DELETE requests.
- Every protected request must use a valid session and, where applicable, a business membership. Business identifiers are UUIDs.
- List endpoints return at most 100 import rows in this pilot; pagination can be added when result volume requires it.
- Errors follow `{ "error": { "code": "...", "message": "...", "details": {} } }` except serializer field validation, whose `details` contains the field errors.
- Amounts are decimal strings in responses. Currency is per import; values are never converted across currencies.
- The `amount` field is a user-mapped source field. Sums are literal source-column sums and do not imply revenue, profit, cash flow, or accounting advice.

## Endpoints

### `GET /api/health/`

Public liveness response: `{ "status": "ok" }`. It does not guarantee database readiness.

### `GET /api/auth/csrf/`

Public. Returns `{ "csrf_token": "..." }` and sets the CSRF cookie via Django middleware.

### `POST /api/auth/register/`

Creates an account, business, owner membership, and authenticated session atomically.

```json
{
  "email": "owner@example.co.tz",
  "password": "A-long-unique-passphrase-482!",
  "business_name": "Kijani Shop"
}
```

Returns `201 { "user": { "id": 1, "email": "owner@example.co.tz" } }`. Requires CSRF and is throttled. Password validators apply. Email is normalized to lowercase, limited to 150 characters by the selected Django user model, and used as the login name.

### `POST /api/auth/login/`

```json
{ "email": "owner@example.co.tz", "password": "..." }
```

Returns `200` with a user summary and creates a session. Invalid credentials return a generic error; the endpoint is throttled and requires CSRF.

### `POST /api/auth/logout/`

Authenticated and CSRF protected. Clears the session; returns `204`.

### `GET /api/auth/me/`

Returns the current user and their memberships/business details.

### `GET /api/businesses/`

Returns businesses visible to the current user and the user’s role for each.

### `POST /api/imports/preview/`

  Multipart fields: `business_id`, `file`, `data_authorized`. Owner or analyst only. `data_authorized=true` is required before the server returns any sample values. File constraints are 2 MiB, 10,000 non-empty rows, 100 columns, UTF-8, and CSV extension. Returns headers, up to 10 sample rows, row/blank counts, and supported mapping keys. The source file is not retained.

### `GET /api/imports/?business_id={uuid}&limit=50&offset=0`

Business member. Returns `{ "count": n, "next": url|null, "previous": url|null, "results": [...] }`. Default page size is 50; maximum page size is 100. Results are ordered newest first.

### `POST /api/imports/`

Multipart fields:

- `business_id`: workspace UUID.
- `file`: the same CSV shown in preview.
- `mapping`: JSON object such as `{"date":"Date","amount":"Total","product":"Item"}`. `date` and `amount` are required. Optional targets: `quantity`, `product`, `branch`. A source header cannot be mapped twice.
- `currency_code`: three-letter ASCII code; defaults to `TZS`.
- `data_authorized`: `true` only when the user confirms they are authorized to share these business records.
- `confirm_duplicates`: set to `true` only after the server reports duplicates and the user explicitly confirms. Duplicates are preserved; no input row is silently removed.

Dates must be `YYYY-MM-DD`. Amount and quantity accept plain decimal values with up to four fractional digits. Invalid rows abort the entire import. Successful imports are committed atomically and return `201` with import metadata, including the confirmed header-to-field mapping. Identical file bytes cannot be imported twice into the same business.

### `GET /api/imports/{import_id}/?business_id={uuid}`

Business member. Returns import metadata and at most 20 sample records.

### `DELETE /api/imports/{import_id}/?business_id={uuid}`

Business owner only. Writes an audit event, deletes the import, and cascades to its stored rows. Returns `204`.

### `GET /api/analytics/summary/?business_id={uuid}[&import_id={uuid}][&start_date=YYYY-MM-DD&end_date=YYYY-MM-DD]`

Business member. Defaults to the latest 365 calendar days through today. Optional start and end dates must both form a valid inclusive range no longer than 366 days. Returns period, matching row/file counts, and literal amount-column sums by currency, day, and product label. An optional import filter restricts the summary. Overlapping files are not reconciled and may count activity more than once. No revenue/profit formulas, forecasting, or currency conversion are applied.

## Roles

| Operation | Owner | Analyst | Viewer |
|---|---:|---:|---:|
| List own business/imports | Yes | Yes | Yes |
| Preview/import data | Yes | Yes | No |
| View summaries and import samples | Yes | Yes | Yes |
| Delete an import | Yes | No | No |

Roles are enforced on the backend. A missing or non-member business is returned as not found to reduce cross-tenant resource disclosure.
