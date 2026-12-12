# Use Cases — Biashara Intelligence

**Status:** Provisional scenarios for customer and product review  
**Prepared:** 12 December 2026

Use cases assume the candidate import-and-analysis workflow. Validate each with a target customer before treating it as in scope.

## UC-001 — Review an analysis from business records

**Primary actor:** Business owner  
**Goal:** Understand one recurring business decision using records the owner is authorized to share.  
**Preconditions:** Segment and decision selected; source data permission established; metric definitions approved.

**Main flow**

1. Owner selects the business and analysis period.
2. Owner uploads or selects a permitted data source.
3. System previews fields and quality issues.
4. Owner confirms a valid field mapping.
5. System calculates only approved metrics.
6. Owner inspects definitions, source coverage, and the supporting records.
7. Owner exports or acts outside the system; the product does not execute a consequential action.

**Alternative flows**

- If a required field is missing, the system explains the issue and marks dependent metrics unavailable.
- If records fail validation, the system reports them and awaits correction or an explicitly allowed exclusion.
- If the history is insufficient for a forecast, the system does not show a forecast.

**Candidate acceptance criteria**

- Given a file with an unmapped required field, when the owner previews it, then the system identifies the field and does not claim a valid analysis.
- Given records that pass the approved rules, when a metric is shown, then its period, unit, formula reference, and source coverage are available.
- Given missing cost records, when the owner requests gross or net profit, then the system explains why that measure is unavailable instead of deriving it from sales alone.

## UC-002 — Investigate a stock decision

**Primary actor:** Owner or inventory lead  
**Goal:** Assess a possible reorder, stock-out, or slow-stock issue.  
**Preconditions:** A product/stock dataset and an approved calculation definition exist.

**Main flow**

1. User selects an item or approved product group and period.
2. System presents observed sales and stock evidence with data gaps.
3. System shows a proposed indicator only if required history, stock position, units, and other approved inputs are present.
4. User reviews the evidence and decides whether to reorder.

**Candidate acceptance criteria**

- Given missing current stock or inconsistent units, when the user views an item, then the system does not claim a reliable reorder recommendation.
- Given valid inputs, when an indicator is shown, then the time window and formula assumptions are visible.

## UC-003 — Correct an import mapping or data issue

**Primary actor:** Owner, accountant, or authorized data-entry user  
**Goal:** Resolve a data issue before relying on analysis.

**Candidate acceptance criteria**

- The user can see which rows and fields failed and why.
- The system does not silently discard or rewrite business records.
- Any permitted correction or exclusion is explicit and traceable.

## UC-004 — Enforce business data permissions (conditional)

**Primary actor:** Any authenticated business user  
**Goal:** Access only the records permitted by the user’s business membership and role.

This use case applies only if multi-tenant user accounts are approved. Candidate negative scenario: a user attempts to request another business’s record by changing an identifier; the backend denies access and records the security event according to approved logging rules.

## Unresolved use cases

Registration, employee invitation, direct POS entry, mobile-money/bank integration, automated alerts, machine-learning forecasts, and customer-facing reports remain out of scope until discovery validates a buyer need and data availability.
