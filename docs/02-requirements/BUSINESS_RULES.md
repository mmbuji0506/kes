# Business Rules — Biashara Intelligence

**Status:** Provisional; metric policy is not approved  
**Prepared:** 12 December 2026

The product description proposes sales, inventory, and financial analysis. This document records guardrails and unresolved formula decisions. It does not authorize specific accounting treatment.

| ID | Candidate rule | Current treatment |
|---|---|---|
| BR-001 | Every reported metric must identify its period, unit, source coverage, and approved formula. | Required as a product integrity principle; exact UI and lineage depth open. |
| BR-002 | Missing, invalid, duplicate, or unmapped source records must be surfaced; they must not be silently discarded. | Required by the KES data-engineering instructions. Detailed handling and correction policy open. |
| BR-003 | “Revenue” must distinguish sales from refunds, discounts, taxes, and cancelled transactions according to an approved definition. | Formula and source fields are open. Do not label a total as revenue until agreed. |
| BR-004 | “Gross profit” requires an approved cost-of-goods-sold method aligned to the available purchase/inventory records. | No value shall be presented if reliable cost data or valuation policy is absent. |
| BR-005 | “Net profit” requires defined operating expenses, period alignment, and allocation rules. | Excluded from initial claims until an accountant and target customer approve a reproducible method. |
| BR-006 | Stock velocity, slow-moving stock, and reorder indicators must define the time window, units, current stock basis, and supplier lead-time assumptions. | No threshold or formula approved. |
| BR-007 | Forecasts must be distinguished from observed or calculated historical values and must show assumptions and uncertainty. | Forecasting remains out of MVP until data sufficiency and baseline performance are validated. |
| BR-008 | Currency and time-zone handling must be explicit for every imported record and result. | TZS and Tanzania business time are candidate defaults; confirm source formats and cross-border needs. |
| BR-009 | A business user may access only the business data and actions allowed by an approved role. | Requires an access-control matrix and object-level authorization design if accounts are in scope. |
| BR-010 | No system-generated insight shall automatically execute a purchase, transfer, lending, or financial action in the initial product. | Proposed safety boundary; confirm with owner. |

## Accounting review required

Before any profit-related requirement is approved, a qualified accountant should review definitions for cash versus accrual basis, taxes, refunds, discounts, inventory valuation, cost allocation, expense timing, and reporting periods. The product must state whether a result is management information or a statutory/accounting statement; it must not imply equivalence without validation.
