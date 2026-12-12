# Security Policy — Biashara Intelligence

## Scope

This policy describes the current pilot controls. It does not assert that the application is production-secure or vulnerability-free.

## Controls implemented

- Django password hashing, registration-time password validators, generic login errors, and throttled authentication endpoints.
- Session-based authentication, HTTP-only/SameSite cookies, CSRF protection on mutations, and production-mode secure cookie settings.
- Production trusts `X-Forwarded-Proto` only when explicitly enabled for a reverse proxy that strips client-supplied values; HSTS subdomain/preload behavior is separately configured.
- Backend business membership and role enforcement for imports, summaries, import samples, and deletion.
- Bounded UTF-8 CSV parsing, strict header/type/date/decimal checks, no formula evaluation, no raw-file retention, and atomic persistence.
- Tenant-constrained object lookups and generic not-found behavior for missing/non-member business resources.
- Audit events for import creation and deletion; sensitive raw CSV values are not copied into audit metadata.
- JSON responses by default; safe error envelope without stack traces.
- No third-party remote font or analytics assets in the frontend.

## Before production

1. Configure a unique secret through a managed secret store, HTTPS, secure cookies, trusted hosts/origins, HSTS after validating the real domain/proxy topology, and a private database network.
2. Complete a privacy data inventory and qualified legal review for the Tanzania Personal Data Protection Act and applicable Zanzibar/Mainland treatment.
3. Decide retention/deletion, backup expiry, breach response, access reviews, account recovery, and MFA requirements.
4. Scan dependencies and container images, run SAST and authorized dynamic tests, review file-upload controls, and independently test tenant authorization.
5. Complete restore testing, monitoring/alerting, incident response, and operations ownership.

## Reporting

Security findings should include affected component, reproducible evidence, severity, remediation, and a verification procedure. Never include live credentials or customer records in a report.
