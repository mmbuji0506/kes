# Functional Requirements — Biashara Intelligence

**Status:** Provisional; validate before approval  
**Prepared:** 12 December 2026

All requirements below are candidates derived from the discovery recommendation to test analysis over permitted existing records. If interviews establish that the first product must capture transactions, these requirements will need to be revised.

| ID | Proposed requirement | Candidate acceptance evidence | Status |
|---|---|---|---|
| FR-001 | The system shall identify the selected business/workspace and analysis period for each result. | Result identifies the business and date range used. | Proposed; tenancy and segment undecided. |
| FR-002 | The system shall accept a data source selected for the approved pilot and show a preview before processing. | User can inspect rows, columns, and detected types before confirming. | Proposed; supported formats unknown. |
| FR-003 | The system shall allow a user to map source fields to the approved data dictionary. | Mapping is visible and can be corrected before analysis. | Proposed; source systems unknown. |
| FR-004 | The system shall report invalid, missing, duplicate, and unmapped records and shall not silently discard them. | Import result shows counts and row-level reasons; user can correct or explicitly exclude records under an approved rule. | Proposed; consistent with KES data-quality standard. |
| FR-005 | The system shall calculate only metrics whose input fields and formulas have been approved. | Each metric can be reproduced from the input records and its versioned definition. | Proposed; metrics/formulas not yet selected. |
| FR-006 | The system shall display the metric definition, date range, source coverage, and relevant data limitations with each analytical result. | User can inspect how a result was produced and what data is missing. | Proposed; validate user comprehension. |
| FR-007 | The system shall allow filtering only by dimensions supported by the approved data (for example product, branch, or period). | Filters do not invent categories or imply unavailable records. | Proposed; dimensions depend on segment and data. |
| FR-008 | The system shall provide an export of the approved result and its definition. | Export retains period, units, and calculation labels. | Proposed; format and access policy open. |
| FR-009 | If a metric’s required data is absent or fails an approved quality rule, the system shall mark the result unavailable and explain why. | No numeric value or forecast is presented as valid when mandatory inputs are missing. | Proposed; quality rules open. |
| FR-010 | If business accounts are supported, the system shall enforce business membership and role permissions on every protected backend operation. | Unauthorized cross-business access is denied and covered by approved authorization tests. | Required if multi-tenant accounts are in scope; roles open. |
| FR-011 | The system shall not generate a forecast until the approved sufficiency checks and baseline evaluation are met. | Insufficient history produces a clear “not available” result and reason. | Proposed; threshold and forecasting target open. |
| FR-012 | The system shall not automatically place orders or execute financial actions from an insight. | User retains the decision; no action is executed by the analysis feature. | Proposed MVP boundary. |

## Exclusions pending evidence

No requirement currently approves business registration, staff invitation, POS sales entry, payment processing, bank/mobile-money connection, AI assistant, or multi-branch consolidation. Add these only if the selected customer workflow requires them and the owner approves the expanded scope.
