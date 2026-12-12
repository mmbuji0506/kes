# System Architecture — Biashara Intelligence

**Status:** Implemented pilot architecture; production design remains open  
**Version:** 0.1  
**Prepared:** 12 December 2026  
**Basis:** Provisional requirements in `docs/02-requirements/`; no customer field research has been completed.

## Implemented architecture decision

For an initial, narrowly scoped analytics pilot, use a **modular monolith** with a React web client, a Django REST Framework API, and PostgreSQL. Keep ingestion, validation, metric definitions, and reporting as explicit backend modules. Use bounded, auditable calculations; do not introduce microservices, a data warehouse, message broker, or ML platform until evidence justifies them.

This implementation follows the owner’s explicit instruction to begin the project. It reads owner-provided CSV records and returns explainable source-amount summaries. The first target segment remains unvalidated. If customer discovery instead selects transaction capture/POS as the product, revisit the architecture before expanding the implementation.

## Context and constraints

- The project is pre-development and has no application repository.
- The requirements are provisional. The first segment, decision, source format, workload, hosting region, and metric definitions are unknown.
- The project input lists Django REST Framework, PostgreSQL, React, pandas/NumPy, and Docker as preferences, subject to evaluation.
- Tanzania-facing products already bundle POS, inventory, and reports. Replacing them is not yet justified.
- Business records may be commercially sensitive or include personal data; data minimization and access control are architectural concerns from the first implementation.

## Proposed system shape

1. **React web application:** user-facing workflow for a selected import and analysis task. Responsive/mobile usability is a requirement to validate; no design system is approved.
2. **Django REST Framework application:** authentication boundary, business permissions, import orchestration, validation, metric calculation, and result APIs.
3. **PostgreSQL:** account/tenant metadata, import metadata, approved structured records, calculation definitions, and audit events, subject to a data-retention decision.
4. **Analysis module:** deterministic, versioned Python calculations. pandas/NumPy may be used behind a defined interface for bounded batch analysis; benchmark before relying on in-memory processing at scale.
5. **File staging:** temporary upload location with strict size/type limits and malware/content validation before parsing. Whether raw source files are retained is an open privacy decision.
6. **Operations:** Docker for reproducible local development; separate deployed environments and managed hosting are design requirements, but cloud provider and deployment topology remain open.

## Module boundaries

- **Identity and access:** users, business membership, roles, tenant checks.
- **Import:** file reception, source mapping, import status, idempotency.
- **Data quality:** type/format checks, duplicates, missing values, validation results.
- **Business data:** normalized, selected records needed by the chosen workflow.
- **Analytics:** named, versioned formulas and data sufficiency checks.
- **Reporting:** filters, explainability, export, and result presentation.
- **Audit and operations:** security-relevant events, errors, job status, and operational health.

These are logical boundaries within one deployable application. They do not imply separate services or separate databases.

## Security and privacy direction

- Enforce object-level and tenant-level authorization in the backend for every protected operation.
- Apply least privilege to users and service identities.
- Minimize uploaded personal and commercially sensitive data; define retention/deletion before collecting production data.
- Protect uploads from parser abuse, path traversal, oversized files, malware, and spreadsheet-formula injection on export.
- Keep secrets out of source control; use environment-specific secret storage.
- Record access and material data changes without logging raw sensitive records or credentials.
- Complete a threat model and legal review before a production-data pilot. Tanzania’s Personal Data Protection Act is relevant; this architecture is not legal advice.

## Scale and evolution

Begin with one deployable API and relational database. Use pagination and bounded queries. Keep analysis interfaces independent of HTTP so calculation logic is testable. If pilot evidence shows large/slow imports, introduce a background worker and queue as a measured change. If several teams/services or independent scaling needs later emerge, revisit service boundaries. Neither is currently justified.

## Decisions requiring review

1. Accept the analytics-over-existing-records assumption for the first build, or redirect to POS/data capture.
2. Approve a single initial segment and first decision workflow.
3. Approve the modular-monolith direction and preferred stack.
4. Decide whether source files are retained, where they are staged, and for how long.
5. Confirm the pilot geography and data-handling/legal review path.

The pilot schema, API, and UI are implemented under the scoped decisions above. Remaining material decisions (target segment, retention, metrics, production region and operational targets) are still open and must be resolved before production use.
