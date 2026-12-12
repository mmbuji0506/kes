# Security Audit Report

**Date:** 12 December 2026  
**Status:** Limited local code and configuration review; not an independent certification

## Executive summary

No critical or high-severity exploitable defect was confirmed in the reviewed pilot. One medium privacy control gap was corrected: preview values are now gated by a user authorization confirmation in both the interface and API. Production proxy trust was also changed from an implicit setting to an explicit opt-in.

The application is **not cleared for production use**. The production domain/proxy topology, HSTS policy, privacy basis and retention, staging/production database and recovery checks, operational controls, and independent security testing remain open. The results describe this local workspace only.

## Scope and method

Reviewed Django settings, authentication and API views, role/tenant checks, CSV parsing and persistence, data models, React import flow, environment/deployment documentation, and available test evidence. No production service or customer dataset was accessed.

Evidence gathered:

- `manage.py test core`: 21 tests passed on SQLite and again on local Compose PostgreSQL 16.16, including preview authorization, CSRF, role checks, tenant isolation, CSV validation, and import atomicity.
- `manage.py check --deploy` with synthetic production configuration: HSTS subdomain and preload warnings remain because those settings are intentionally not enabled without a verified domain topology. HSTS unset also produces Django's missing-HSTS warning.
- `uv audit --preview-features audit --no-managed-python --python-version 3.14 --no-dev`: no known vulnerabilities or adverse project statuses reported in 8 packages at scan time.
- The frontend production dependency audit in the test report found no known vulnerabilities.
- The Django security release page lists 6.1.4 as the current 6.1 patch; the lockfile resolves Django 6.1.4. [Django security release](https://www.djangoproject.com/weblog/2026/dec/02/security-releases/)

Not performed: SAST, container image scanning, staging/production PostgreSQL verification and backup restore, browser-based dynamic testing, independent penetration testing, production configuration validation, or privacy/legal review. No vulnerability-free claim is made.

## Findings

| ID | Severity | Finding | Status |
|---|---|---|---|
| SEC-001 | Medium | CSV preview returned raw sample values before the user confirmed authority to upload/share the data. | **Resolved** in this review; see verification below. |
| SEC-002 | Medium | Production trusted `X-Forwarded-Proto` unconditionally, which is safe only when a trusted proxy overwrites client-supplied values. | **Mitigated**: trust is now opt-in; deployment topology still needs verification. |
| SEC-003 | Medium | HSTS is unset by default; production must choose duration and subdomain policy after confirming the domain and HTTPS coverage. | Open production gate. |
| SEC-004 | Low | No Content Security Policy is configured. No unsafe React HTML injection was found in the inspected source, but CSP defense-in-depth is absent. | Open hardening item. |
| SEC-005 | Low | Audit events reside in the application database and are not protected by an immutable external audit sink. | Open operational risk. |
| SEC-006 | Medium | Retention, backup expiry, privacy roles, and legal basis for real business data remain unapproved. | Open production gate. |

## Remediation evidence

For SEC-001, `CsvPreviewView` now requires `data_authorized=true` before returning sample values; the frontend requires the user to check the authority statement before sending the file. A regression test verifies an unconfirmed request receives `data_authorization_required`. Backend tests (21) and the frontend production build passed.

For SEC-002, `SECURE_PROXY_SSL_HEADER` is now set only when `DJANGO_TRUST_X_FORWARDED_PROTO=1` in production. The default was verified as unset. HSTS subdomain and preload flags are independent opt-ins. A deployment must still prove that the selected proxy strips incoming forwarded-protocol headers and writes its own trusted value.

## Release recommendation

Keep the application in local/synthetic-data pilot use. Complete the open production gates in [Security Remediation Plan](SECURITY_REMEDIATION_PLAN.md), then repeat the review against the selected deployment topology and data-handling policy.
