# Final Release Checklist

**Current release status:** **NOT READY FOR PRODUCTION**  
**No production deployment was performed.**

## Completed local evidence

- [x] Backend unit/API suite passes: 21 tests.
- [x] WSL Compose PostgreSQL 16.16 migrations and the 21-test backend suite pass on host port `5434`.
- [x] Frontend production build passes.
- [x] Python advisory scan reports no known vulnerabilities in 8 packages at scan time.
- [x] Frontend production dependency audit reported no known vulnerabilities.
- [x] Migration consistency check passed in final validation; no database models changed in this review.
- [x] Local production-settings review used synthetic values and identified deliberate HSTS/domain decisions.
- [x] CSV preview requires user authorization confirmation in both UI and API.
- [x] Proxy trust and HSTS subdomain/preload behavior are explicit opt-ins.

## Required before any production release

- [ ] Owner approves discovery direction, target segment, workflow, and MVP scope.
- [ ] Customer evidence supports the selected problem and willingness to pay.
- [ ] Metric definitions, data quality policy, and accounting review are approved where applicable.
- [ ] Privacy/legal review approves data basis, retention/deletion, backups, processor locations, and privacy contact.
- [ ] Production domain, TLS, reverse proxy, host/origin allowlists, HSTS, and secret management are verified.
- [ ] PostgreSQL migration and integration tests pass in staging.
- [ ] Backup restore and deletion/backup-expiry behavior are verified.
- [ ] SAST, container scan, authorized DAST, and independent authorization review are complete.
- [ ] Browser, accessibility, performance, and representative-device testing are complete.
- [ ] Monitoring, alerting, incident response, access reviews, recovery objectives, and operational ownership are documented.
- [ ] Git history, peer review, and CI gates are established.
- [ ] Human release authorization is recorded.
