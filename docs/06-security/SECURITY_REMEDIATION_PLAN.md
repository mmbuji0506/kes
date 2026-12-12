# Security Remediation Plan

**Date:** 12 December 2026  
**Release status:** Local pilot only; do not deploy to production

## Completed in this review

1. Require data-sharing authorization before CSV preview samples are returned; enforce it in the UI and API.
2. Make reverse-proxy protocol trust explicit and disabled by default.
3. Make HSTS subdomain and preload behavior independent opt-ins.
4. Add a regression test for missing preview authorization and update the API/privacy documentation.

## Required before production data

| Priority | Action | Acceptance evidence |
|---|---|---|
| P0 | Select the production domain, TLS termination point, and trusted proxy topology. | Documented request path; proxy is the only path to the app; incoming `X-Forwarded-Proto` is stripped and replaced; production config is tested. |
| P0 | Set a positive HSTS duration only after HTTPS works. Decide separately whether all subdomains support HTTPS; do not use preload without explicit domain-owner approval. | `manage.py check --deploy` reviewed for the actual environment; browser HTTPS behavior verified. |
| P0 | Approve privacy basis, data inventory, retention/deletion, backup expiry, processor locations, and breach/request handling with qualified counsel. | Signed operational policy and user-facing notice reviewed for the actual data flow. |
| P0 | Promote the passing local PostgreSQL migration/API suite to staging and test recovery. | Staging migration, tenant/role suite, backup restore, and deletion/expiry checks. Local Compose PostgreSQL 16.16 migrations and all 21 backend tests pass. |
| P0 | Complete SAST, container scanning, authorized dynamic testing, and independent tenant-authorization review. | Saved scan reports with all high/critical findings fixed or formally accepted. |
| P0 | Establish monitoring, incident response, access review, secret rotation, and support ownership. | Runbooks, alert tests, and named operational owner. |

## Recommended hardening

| Priority | Action | Acceptance evidence |
|---|---|---|
| P1 | Add a restrictive Content Security Policy, initially in report-only mode. | No unexplained violations during UI and API use; enforced policy checked in supported browsers. |
| P1 | Define audit-event retention and export to a restricted, tamper-resistant log sink. | Deletion/import events remain available under approved retention; access is separated from app operators. |
| P1 | Decide account recovery, email verification, and MFA for owners/admins. | Approved authentication policy and tests. |
| P1 | Expand role/action tests to cover each API operation for owner, analyst, viewer, non-member, and unauthenticated callers. | Traceable authorization matrix with passing tests. |
| P2 | Add recurring dependency and image scans in CI after the repository and CI provider are approved. | Automated report on each change and scheduled refresh. |
