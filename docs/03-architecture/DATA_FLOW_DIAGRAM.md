# Data Flow Diagram — Biashara Intelligence

**Status:** Proposed flow for analytics-over-existing-data pilot  
**Prepared:** 12 December 2026

```mermaid
flowchart TD
    S[Business source records] -->|Owner-authorized export| U[User selects upload]
    U --> A[API: authenticate, authorize, size/type checks]
    A --> T[Temporary untrusted staging]
    T --> P[Parser and schema mapping]
    P --> Q[Validation: types, missing, duplicates, referential checks]
    Q -->|Issues| R[Preview and correction feedback]
    R --> U
    Q -->|User confirms accepted data| C[(Transactional persistence)]
    C --> M[Approved metric calculation]
    M --> E[Explainable result with quality status and lineage]
    E --> V[Authorized dashboard / export]
    T -->|Retention policy pending| D[Deletion or approved retention]
```

## Trust boundaries and controls

- The source file crosses from the business owner’s environment into the application and is untrusted.
- Authentication and business authorization occur before upload, analysis, or export.
- Parsing is a high-risk boundary; constrain formats, size, runtime, and memory, and never execute file contents.
- Validate all rows before committing; do not silently drop invalid data.
- Derived metrics are not authoritative until formulas and accounting meaning are approved.
- Source-file retention and deletion are unresolved design decisions; default to minimizing persistence.

This diagram excludes bank, mobile-money, POS-provider, and external analytics integrations because none are approved.
