# Test Execution Report

**Date:** 12 December 2026  
**Status:** Local verification on SQLite and PostgreSQL

## Backend

- `manage.py makemigrations core`: completed; generated `0001_initial.py`.
- `manage.py migrate`: passed against local SQLite; built-in and `core` migrations applied.
- `core.0002_importbatch_field_mapping`: applied cleanly; records the approved CSV header mapping for traceability.
- `manage.py check`: passed, no issues reported.
- `manage.py makemigrations --check --dry-run`: passed, no model changes pending.
- `manage.py test core` on SQLite: 21 tests passed after adding a regression test that CSV preview requires a data-authorization confirmation. The suite covers registration/password validation/CSRF, business role checks and tenant isolation, CSV validation and import atomicity, duplicate and data-sharing confirmation, summaries/date bounds, pagination, and owner deletion audit.
- `manage.py migrate --noinput`: all migrations applied to the WSL Compose PostgreSQL 16.16 service on host port `5434`.
- `manage.py test core` against WSL Compose PostgreSQL: 21 tests passed in 30.031 seconds; the test database was destroyed after the run.
- Python dependency advisory scan: `uv audit --preview-features audit --no-managed-python --python-version 3.14 --no-dev` passed; no known vulnerabilities or adverse project statuses in 8 packages at scan time.
- Production settings review: `manage.py check --deploy` ran with synthetic production settings. HSTS subdomain and preload warnings remain because those options are deliberately off pending review of the actual domain topology. HSTS unset also produces Django's missing-HSTS warning.

## Frontend

- `pnpm build`: passed using Vite 8.4.2 after the preview authorization UI change; output bundle generated in ignored `frontend/dist/`.
- `pnpm audit --prod --audit-level=high`: passed; no known production frontend vulnerabilities reported.
- `uv lock --check --python C:\Python314\python.exe`: passed; lockfile is consistent with `pyproject.toml`.
- Relative Markdown links in `docs/`: all resolve.
- `docker compose config -q`: passed; the local PostgreSQL service configuration parses.
- Login CSRF smoke check through the Vite proxy: the `127.0.0.1:5173` origin passed CSRF validation and reached credential validation (expected HTTP 400 for a deliberately invalid test account).

## Not run

- Staging/production PostgreSQL verification and backup/restore testing.
- Browser automation, responsive/accessibility audit, performance/load tests, SAST, container image scan, and authorized penetration tests.
- Production deployment or production-data tests.

## Evidence limits

Tests passed locally on SQLite and on the project Compose PostgreSQL container. The workspace’s uv-managed interpreter path was inaccessible, so Django commands ran with the available system Python and the packages installed in `.venv`; explicit Python selection was used for the lock check and dependency audit. Advisory scans are point-in-time checks and do not establish production readiness or security certification. Staging/production database behavior and backup recovery remain unverified.
