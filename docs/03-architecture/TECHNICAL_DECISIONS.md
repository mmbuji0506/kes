# Technical Decision Records — Biashara Intelligence

**Status:** Pilot implementation decisions; reviewed production choices remain open  
**Prepared:** 12 December 2026

## ADR-001 — Modular monolith for the first product increment

**Status:** Implemented for pilot  
**Context:** Product scope, workload, and team size are not validated. The initial candidate is a data import and analysis workflow.  
**Decision:** Use a single deployable backend with explicit domain modules and a separate web client.  
**Why:** Keeps deployment and operations simple while supporting clear separation between access control, import, validation, analytics, and reporting.  
**Alternatives:** Microservices (adds operational complexity without evidence of independent scaling or team ownership); serverless functions (could fit a batch workflow, but hosting/operational requirements are not known).  
**Revisit when:** Measured load, availability, team ownership, or independent scaling needs justify splitting components.

## ADR-002 — Preferred application stack

**Status:** Implemented, based on owner-supplied preferences  
**Decision:** React UI, Django REST Framework API, and PostgreSQL. Use Python analysis code behind a separate module boundary.  
**Compatibility/versions:** Do not pin versions in this draft. Before implementation, verify currently supported releases, compatibility, security advisories, licensing, and hosting support against official project documentation.  
**Alternatives:** Reassess if an approved integration, team capability, or deployment constraint is incompatible.

## ADR-003 — Deterministic analytics before machine learning

**Status:** Implemented for pilot  
**Decision:** First metrics must use documented, testable formulas and baseline comparisons. Do not include ML in the first increment.  
**Why:** Historical data sufficiency and customer value have not been established; a model would add failure modes and could imply certainty the data does not support.  
**Revisit when:** A selected use case has sufficient permitted history, a baseline, a measurable benefit, evaluation data, and an owner-approved monitoring plan.

## ADR-004 — Start with a file-based data source only if discovery confirms it

**Status:** Implemented for pilot (single CSV import only)  
**Decision:** Prefer one supported CSV export for a pilot if target customers can provide it reliably; do not build generic connectors or a new POS before validating source availability.  
**Why:** Minimizes integration scope and avoids replacing current operational systems.  
**Open:** Source system, schema, export rights, and CSV suitability are unknown.

## ADR-005 — Avoid a message broker and separate data warehouse initially

**Status:** Implemented for pilot  
**Decision:** Keep bounded pilot data in PostgreSQL and run calculations within the application boundary. Add a queue, worker, or analytical store only after observed data volume/latency requires it.  
**Risk:** In-memory pandas processing may not scale to large uploads; determine resource limits through representative pilot measurements.

## ADR-006 — Infrastructure provider not selected

**Status:** Open  
**Decision:** Use Docker for reproducible development; defer cloud provider, hosting region, and production topology pending budget, data-flow/legal review, operations capability, and recovery requirements.
