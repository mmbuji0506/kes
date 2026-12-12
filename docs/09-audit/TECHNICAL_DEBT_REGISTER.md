# Technical Debt Register

**Reviewed:** 12 December 2026

| ID | Priority | Debt / risk | Evidence | Next action |
|---|---|---|---|---|
| TD-001 | P0 product gate | Segment, recurring decision, data access, and willingness to pay are unvalidated. | Discovery report labels the need as a hypothesis; no interviews or paid pilot evidence are recorded. | Run the approved customer discovery plan before expanding product scope. |
| TD-002 | P0 production gate | Production topology, privacy basis, retention, and backup policy are open. | No production infrastructure or restore configuration; privacy notice records retention/backup expiry as unresolved. | Resolve items in the release checklist before using production data. |
| TD-003 | P1 production gate | Managed/staging PostgreSQL and recovery behavior remain unverified. | Local Compose PostgreSQL 16.16 migrations and 21 backend tests pass; no staging or backup restore test was run. | Repeat migration and authorization/import suite in staging; test restore and deletion/expiry behavior. |
| TD-004 | P0 security gate | Independent security assurance is incomplete. | SAST, image scanning, DAST, and penetration testing were not run. | Complete security remediation plan with approved test scope. |
| TD-005 | P1 data quality | Import issues are not fully correctable in product. | Invalid rows abort the import; unmapped columns are visible at preview but no row correction or explicit exclusion workflow exists. | Validate acceptable cleanup burden with customers before designing a resolution workflow. |
| TD-006 | P1 analytics | Summary queries and per-business growth limits are unbenchmarked. | No load/performance tests; total record count per tenant is uncapped. | Define expected volume and run query/load profiling after segment/data validation. |
| TD-007 | P1 privacy | Audit events are stored in the application DB and business deletion cascades them. | No external immutable sink or retention rule. | Decide legal audit retention and separate privileged log access. |
| TD-008 | P1 defense in depth | No Content Security Policy is configured. | Django settings define other browser security headers but no CSP. | Pilot a report-only policy and then enforce a compatible policy. |
| TD-009 | P1 UX | Responsive styling exists, but accessibility and real-device workflows are not validated. | No browser automation, assistive technology, or field usability study. | Test with representative users/devices after the workflow is selected. |
| TD-010 | P1 change control | No Git repository or CI workflow is present in the workspace. | No `.git` directory or automated build/security pipeline. | Establish version control and reviewed CI before collaborative or production changes. |
| TD-011 | P2 product | Export and drill-through workflow are absent. | No export API; detail endpoint exposes limited sample rows only. | Add only if the validated owner workflow requires it. |
