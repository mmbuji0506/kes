# Changelog

## Unreleased

- Added the first Biashara Intelligence pilot implementation: account/business setup, CSV preview and validation, explicit data-sharing and duplicate confirmation, stored imports with field mapping provenance, owner deletion audit, paginated history, and source-amount summaries.
- Require data-authorization confirmation before the API returns CSV preview samples; the UI now asks before uploading and previewing a file.
- Make production trust of `X-Forwarded-Proto`, HSTS subdomain inclusion, and HSTS preload explicit environment settings instead of implicit assumptions.
- Publish the local PostgreSQL container on host port `5434` by default and retain container port `5432`, avoiding collisions with PostgreSQL and Docker Desktop listeners on `5432`/`5433`.
- Include both `localhost:5173` and `127.0.0.1:5173` as development CSRF trusted origins so either local Vite URL can authenticate.
- Kept profit, accounting statements, forecasts, POS capture, external integrations, and automated purchasing out of scope.
