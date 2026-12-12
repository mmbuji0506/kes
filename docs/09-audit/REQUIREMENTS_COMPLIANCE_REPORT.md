# Requirements Compliance Report

**Assessment date:** 12 December 2026  
**Status:** Candidate requirements reviewed; no approved baseline exists

The project discovery brief and SRS remain drafts. The table below reports evidence against the proposed functional requirements only. It does not turn them into approved commitments.

| Requirement | Status | Evidence / gap |
|---|---|---|
| FR-001 — identify business and analysis period | Partial | Summary response includes the business and date range; dashboard shows the selected period. Branch selection is not supported. |
| FR-002 — select source and preview before processing | Implemented for pilot CSV | CSV preview returns headers, sample rows, and row/blank counts after role and data-authorization checks. Other formats/sources are not supported. |
| FR-003 — map fields | Implemented for pilot fields | Date and amount are required; quantity, product, and branch are optional. Mapping is persisted on the import. |
| FR-004 — surface invalid/missing/duplicate/unmapped data | Partial | Invalid rows abort the import with bounded row/field errors; blank and mapped-value duplicate rows are counted. No correction/exclusion flow or explicit unmapped-column quality report exists. |
| FR-005 — calculate approved metrics only | Partial | The app shows a literal amount-column sum and labels its limits. No customer/accountant-approved metric or formula exists. |
| FR-006 — show definition, period, coverage, limitations | Partial | Period and aggregation caveat are displayed; full source coverage/lineage is not attached to every result. |
| FR-007 — filter by supported dimensions | Partial | The summary supports period and optional import selection, and groups by currency/date/product. Branch filtering is not implemented. |
| FR-008 — export approved result and definition | Not implemented | No export endpoint or file workflow exists. |
| FR-009 — mark metrics unavailable when inputs fail quality rules | Not implemented | No metric quality thresholds are approved; no unavailable-metric state exists. |
| FR-010 — enforce membership and role permissions | Partially implemented | Backend membership and role checks protect current endpoints, with tenant-isolation and viewer-denial tests. Full role/action matrix and membership administration are not implemented. |
| FR-011 — no forecast without sufficient data/baseline | Satisfied by exclusion | No forecast is produced. Sufficiency thresholds and baseline evaluation remain undefined. |
| FR-012 — do not execute purchases/financial actions | Satisfied by exclusion | The app has no purchasing or financial action execution. |

## Decision

The application implements a technical import/summary slice, not the proposed full analytics product. Before marking these requirements compliant, the owner must approve the discovery segment/workflow and customers must validate the source data and decision value. Accounting terms such as revenue, gross profit, and net profit remain excluded pending policy and accountant review.
