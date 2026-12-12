# Non-functional Requirements — Biashara Intelligence

**Status:** Provisional requirements and unresolved targets  
**Prepared:** 12 December 2026

No numeric service-level or performance targets are set because expected workload, user count, data volume, operating budget, and customer expectations have not been established. Targets must be agreed before architecture and validated against a representative workload.

| ID | Area | Candidate requirement | Target / evidence needed |
|---|---|---|---|
| NFR-001 | Security | Enforce server-side authentication and authorization for protected data and operations. | Select identity/session model and threat model after roles and product boundary are approved. |
| NFR-002 | Tenant isolation | Prevent users in one business workspace from accessing another business’s data. | Required only if SaaS multi-tenancy is approved; verify with negative authorization tests. |
| NFR-003 | Privacy | Collect only data necessary for the selected workflow; document purpose, access, retention, deletion, and processing location. | Data inventory and legal review under applicable Tanzanian law. |
| NFR-004 | Integrity | Preserve traceability from analytical results to source records and calculation definitions. | Define import history, correction, versioning, and audit requirements. |
| NFR-005 | Reliability | The service shall handle failed imports and partial processing safely, with a clear state and retry path. | Define transaction boundaries and recovery evidence during design. |
| NFR-006 | Performance | Import and analysis response times shall be acceptable for the agreed pilot workload. | Workload model and user-confirmed response target required. |
| NFR-007 | Availability | Service availability shall meet a target appropriate to the workflow’s operating hours. | Determine whether the product is decision support or operational POS; agree target before design. |
| NFR-008 | Connectivity | The product shall behave predictably under the connectivity conditions observed in the chosen segment. | Field observations needed; do not assume offline support or online-only operation. |
| NFR-009 | Usability and accessibility | The selected workflows shall be understandable and usable by the target users; evaluate WCAG 2.2 AA where applicable. | Validate language, literacy, device, assistive-technology, and task success criteria with users. |
| NFR-010 | Maintainability | Metric definitions and data transformations shall be documented and reproducible. | Reviewable data dictionary, transformation notes, and versioned definitions. |
| NFR-011 | Portability / export | Users shall be able to retrieve approved outputs and any stored business data according to the product’s data policy. | Define export scope and deletion/retention policy. |
| NFR-012 | Recovery | Backups and recovery shall protect the agreed data-loss and restoration objectives. | Business owner must set RPO/RTO; no values assumed. |

## Required design inputs

Before approving numeric targets, establish the peak number of businesses and users, monthly records per business, import size/frequency, expected dashboard latency, service hours, support expectations, hosting region, recovery objectives, and the consequence of downtime or a wrong insight.
