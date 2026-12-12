# Component Diagram — Biashara Intelligence

**Status:** Proposed logical view, not an implementation diagram  
**Prepared:** 12 December 2026

```mermaid
flowchart LR
    U[Business user] --> WEB[React web client]
    WEB -->|HTTPS / JSON API| API[Django REST Framework application]
    API --> IAM[Identity and access module]
    API --> ING[Import and staging module]
    ING --> VAL[Data quality and mapping module]
    VAL --> DATA[Business data module]
    DATA --> DB[(PostgreSQL)]
    API --> ANA[Versioned analytics module]
    ANA --> DB
    ANA --> REP[Results and export module]
    REP --> WEB
    API --> AUD[Audit and operational events]
    AUD --> OBS[Monitoring and alerting]
    ING --> TEMP[(Temporary file staging)]
```

## Notes

- This is a logical component view. It does not imply separate services or containers.
- Business-user access must pass backend authorization; frontend visibility is not a security control.
- Temporary file storage and monitoring services are not yet selected.
- If direct transaction capture or POS integrations are approved, add components only after the workflow and regulatory requirements are understood.
