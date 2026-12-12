# Infrastructure Design — Biashara Intelligence

**Status:** Proposed baseline; provider and production deployment open  
**Prepared:** 12 December 2026

## Environments

- **Development:** Docker-based local services; synthetic or explicitly approved test data only.
- **Testing:** isolated configuration and database; no production customer data by default.
- **Staging:** production-like security and migrations, with masked or synthetic data unless separately authorized.
- **Production:** not designed for deployment yet; requires approved hosting, security review, operational ownership, and recovery objectives.

## Logical deployment (candidate)

- React client served over HTTPS.
- Django REST API behind a reverse proxy/load balancer.
- PostgreSQL on a private network, not exposed publicly.
- Temporary upload storage with least-privilege access and lifecycle deletion; provider not selected.
- Central secret management and key rotation; no secrets committed to Git.
- Centralized, redacted logs, metrics, alerts, and security audit events.

## Security and operations baseline

- TLS for network connections and encryption at rest where supported/appropriate.
- Network segmentation between public application edge and database.
- Restricted service identities and administrative access.
- Automated dependency/security checks in CI after stack versions are selected.
- Health checks for API and database connectivity; safe error responses.
- Database backup and restore process, with owner-approved RPO/RTO and retention.
- Documented incident response and data-breach escalation before production use.

## Decisions deferred

Cloud provider, region, container hosting, upload-storage provider, identity provider, production network design, cost target, scaling plan, backup schedule, RPO/RTO, and monitoring vendor are all open. Select these only after geography, data-flow/privacy review, expected workload, budget, and operating capability are known. No deployment is authorized by this document.
