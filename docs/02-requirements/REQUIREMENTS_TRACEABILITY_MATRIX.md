# Requirements Traceability Matrix — Biashara Intelligence

**Status:** Initial, provisional traceability  
**Prepared:** 12 December 2026

Architecture, implementation, and test identifiers are intentionally pending: none have been approved or created. A blank/pending cell is not evidence that a requirement is implemented or tested.

| Business need / source | Requirement | Use case / candidate acceptance | Architecture | Implementation | Test evidence |
|---|---|---|---|---|---|
| BR-001 decision usefulness | FR-005, FR-006, FR-007 | UC-001; metric is explained and tied to source evidence | `docs/03-architecture/` pilot design | `backend/core/views.py`; `frontend/src/App.jsx` | Amount summary tests pass; customer value remains unvalidated |
| BR-002 data availability and quality | FR-002, FR-003, FR-004, FR-009 | UC-001, UC-003; import issues visible and no silent loss | `docs/03-architecture/` pilot design | `backend/core/services/csv_imports.py`; `backend/core/models.py` | Preview, invalid-row atomicity, date and decimal checks pass |
| BR-003 avoid unnecessary replacement | FR-002, FR-008 | UC-001; source-file path tested | Single CSV import selected for pilot | `backend/core/views.py`; `frontend/src/App.jsx` | Import and pagination tests pass; customer source availability remains unvalidated |
| BR-004 transparent metrics | FR-005, FR-006, FR-009 | UC-001, UC-002; formula, coverage, and unavailable state shown | `docs/03-architecture/` pilot design | `ImportBatch.field_mapping`; `backend/core/views.py`; `docs/05-database/DATA_DICTIONARY.md` | Mapping persistence and literal-sum tests pass; accounting metrics are not implemented |
| BR-005 fit user context | User and connectivity requirements in SRS / NFR-008 / NFR-009 | Validate in interviews and observed workflow | Responsive React pilot | `frontend/src/App.jsx`; `frontend/src/styles.css` | Production build passes; no field usability or accessibility audit yet |
| BR-006 commercial value | Discovery gate, not a software FR | Paid pilot commitment and measured outcome | Not applicable yet | Not implemented | Not run; requires customer research |
| BR-007 privacy and access | FR-010; NFR-001–NFR-003; BR-009 | UC-004 (conditional) | `docs/06-security/` threat model and access matrix | `backend/core/permissions.py`; `backend/core/views.py`; `docs/06-security/PRIVACY_NOTICE.md` | Session/CSRF, tenant-isolation, role, and delete-audit tests pass; legal review outstanding |
| Forecasting guardrail | FR-011; BR-007 | UC-001/UC-002 insufficient-history behavior | No forecasting in the pilot | No forecast code | Not applicable; no forecast is presented |

## Traceability rules

1. Each approved business need must map to at least one approved requirement.
2. Each approved functional requirement must map to architecture components, implementation changes, and an acceptance test before release.
3. When a requirement changes, record its rationale, owner, approval, and affected trace links.
4. “Pending,” “not implemented,” and “not run” must be updated only with evidence.
