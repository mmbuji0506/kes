# Threat Model — Biashara Intelligence Pilot

**Status:** Initial design review; not a security certification

## Assets

- Business transaction and stock-derived records.
- User credentials and authenticated sessions.
- Tenant membership and permissions.
- Imports, calculation summaries, and audit events.
- Application secrets and database backups.

## Trust boundaries

1. Browser to same-origin API.
2. Uploaded CSV from a user to the API/parser.
3. Authenticated user to business tenant/object access.
4. API service to PostgreSQL and temporary/runtime storage.
5. Operators and administrators to production records.

## STRIDE review

| Threat | Example | Pilot mitigation | Remaining verification |
|---|---|---|---|
| Spoofing | Credential guessing or session theft. | Password validation, generic login errors, auth throttling, HTTP-only session cookies, CSRF. | TLS/secure-cookie production check, MFA decision, session revocation policy, security testing. |
| Tampering | Malicious CSV values or unauthorized import/delete. | Strict CSV parsing and field validation; authority confirmation before preview/import; roles enforced in API; atomic imports; owner-only deletion. | Fuzz/parser review, full role/action matrix, database hardening. |
| Repudiation | User disputes data deletion or import. | Audit event for import create/delete with actor and counts/digest. | Define audit retention and protect logs from administrator tampering. |
| Information disclosure | Cross-tenant import ID access or sensitive rows in logs. | Business membership checks constrain list, summary, and object lookup; safe errors; raw files not stored. | Full endpoint-by-endpoint tenant test and log review. |
| Denial of service | Oversized/complex CSV or repeated login attempts. | File/row/column limits, Django body caps, rate throttling. | Load/resource tests; parser timeouts and reverse-proxy limits in hosting. |
| Elevation of privilege | Viewer submits import or delete request directly. | Backend role checks; frontend is not trusted for authorization. | Test each role/action pair and administrative access. |

## High-priority residual risks

- No external penetration test or dependency scan has been run.
- No production hosting, TLS, secret store, database network, backup, or monitoring configuration exists.
- The deployment must enable forwarded-protocol trust only behind a proxy that strips client-supplied values; HSTS/subdomain settings remain domain-specific release decisions.
- Account recovery, MFA, account deletion, and membership management are not implemented.
- Tanzania privacy roles, consent/contract basis, data-subject requests, retention, and cross-border transfer need legal review before production use.
- Business records may be inaccurate; summaries are deliberately descriptive and do not claim accounting status.
