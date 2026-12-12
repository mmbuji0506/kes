# Test Plan — Biashara Intelligence

**Status:** Initial pilot test plan

## Scope

- Authentication, password validation, session/CSRF behavior.
- Business membership and owner/analyst/viewer permissions.
- Tenant isolation for import lists, import detail, and summaries.
- CSV extension, encoding, size, row/column bounds, headers, date/decimal validation, mapping, blank/duplicate handling.
- Explicit confirmation that imported records may be shared.
- Summary period validation and bounded date filtering.
- Atomic import behavior and exact-file duplicate protection.
- Summary currency grouping and safe metric labels.
- React production build and responsive/keyboard review.

## Acceptance gates

- No invalid import leaves a batch or partial transaction rows.
- A duplicate record requires explicit confirmation and is preserved after confirmation.
- A user cannot read or mutate another business’s records by changing an identifier.
- A viewer cannot import or delete; analysts cannot delete; owners may delete.
- A source amount sum is labeled literally and never surfaced as profit.
- Frontend bundle builds successfully.

## Test limitations

The backend suite runs with SQLite by default and has also passed against the local Compose PostgreSQL 16.16 container. Staging/production database verification, backup/restore, browser automation, accessibility review, performance/load tests, SAST, container image scanning, and authorized penetration testing remain outstanding.
