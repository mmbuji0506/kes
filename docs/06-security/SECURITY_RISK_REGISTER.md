# Security Risk Register

| ID | Risk | Severity | Mitigation / evidence | Remaining work |
|---|---|---|---|---|
| SEC-001 | Cross-tenant object access. | High | Membership lookup and tenant-scoped imports; regression test for another business UUID. | Expand coverage to every future endpoint and run an independent authorization review. |
| SEC-002 | Malformed or oversized CSV exhausts memory/CPU. | High | 2 MiB, 10,000-row, 100-column caps; strict UTF-8/CSV parser; Django request limits. | Reverse-proxy request limits, resource/load tests, and parser fuzzing. |
| SEC-003 | CSRF or session misuse. | High | SameSite/HTTP-only session cookies; CSRF on authentication mutations and session-auth mutations. | Verify deployed TLS, secure cookies, origin rules, session expiry/revocation, and auth threat model. |
| SEC-004 | Credential guessing. | Medium | Generic login error, Django password validators, authentication throttling. | Distributed-cache throttle policy, MFA/password recovery decisions, dependency scan. |
| SEC-005 | Sensitive business data retained longer than needed. | High | Raw files not persisted; selected fields only; explicit import deletion with audit event. | Approve retention/deletion and audit/backups policy; legal/privacy review. |
| SEC-006 | Deployment misconfiguration exposes debug/errors/database. | High | Production checks require non-debug mode, long secret, explicit hosts, PostgreSQL, secure cookies and HTTPS redirect. | Verify managed secret, reverse-proxy trust, HSTS, private network, and production readiness. |
| SEC-007 | Third-party dependency vulnerability. | Medium | Direct dependencies pinned or bounded and lockfiles generated. | Run vulnerability scanning and update cadence before external pilot. |
| SEC-008 | Export formula injection. | Low (exports currently absent) | No CSV export endpoint implemented. | Apply formula-safe escaping before adding exports. |
