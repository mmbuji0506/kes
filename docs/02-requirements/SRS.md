# Software Requirements Specification — Biashara Intelligence

**Status:** Provisional draft; not approved for implementation  
**Version:** 0.1  
**Prepared:** 12 December 2026  
**Source:** Discovery pack in `docs/01-discovery/`

## 1. Purpose and status

This document captures candidate requirements for evaluating a data-driven business decision workflow. It is based on the supplied project concept and desk research. No customer interviews, consented sample data, incumbent product trials, or paid-pilot tests have yet been completed. Every requirement below is therefore provisional.

This is not an authorization to select an architecture, create application code, collect production data, or launch a product. The requirements must be reviewed and approved after the project owner accepts the discovery direction and resolves the open decisions listed below.

## 2. Product context

Biashara Intelligence is proposed as a business intelligence and decision-support service for businesses in Tanzania. Candidate data includes sales, products, inventory movements, purchases, and expenses. The product might analyze data exported from existing tools or capture data directly; that decision is unresolved.

The first target segment and first decision workflow are unresolved. Candidate cohorts are described in the [Discovery Report](../01-discovery/DISCOVERY_REPORT.md) and [MVP Scope](../01-discovery/MVP_SCOPE.md).

## 3. Goals

- Identify a specific recurring decision for a selected customer segment.
- Determine whether the segment can provide adequate, permitted, and consistent data.
- Produce a traceable result that the user can understand and act on.
- Validate measurable customer value and a paid-pilot offer before committing to a software MVP.

## 4. Non-goals for this draft

- Replacing POS, accounting, payroll, CRM, or inventory systems.
- Supporting every proposed industry or workflow.
- Automating orders, lending, credit scoring, or other consequential decisions.
- Promising profit, savings, forecast accuracy, or availability targets without evidence.
- Requiring machine learning. A baseline calculation must be considered first.

## 5. User roles (hypotheses)

| Role | Candidate responsibility | Status |
|---|---|---|
| Business owner | Chooses the business decision, reviews results, and may purchase a subscription. | Assumed; validate buyer and data authority. |
| Manager / inventory lead | May review stock and branch indicators. | Candidate; segment and permissions unknown. |
| Accountant / bookkeeper | May provide, reconcile, or interpret source records. | Candidate; validate influence and data access. |
| Cashier / sales staff | May create operational records if direct capture is selected. | Not needed if product only imports data. |
| Platform administrator | May support accounts and operations. | Candidate internal role; access boundaries not designed. |

## 6. Functional requirements

See [Functional Requirements](FUNCTIONAL_REQUIREMENTS.md). All FRs are proposed and must be confirmed against primary customer evidence.

## 7. Non-functional requirements

See [Non-functional Requirements](NON_FUNCTIONAL_REQUIREMENTS.md). Measurable targets remain open until workload, sensitivity, and operating expectations are known.

## 8. Business rules

See [Business Rules](BUSINESS_RULES.md). In particular, “profit” and “forecast” are not approved metrics until inputs, formulas, and validation methods are agreed.

## 9. Use cases and acceptance criteria

See [Use Cases](USE_CASES.md). Scenarios are discovery-stage acceptance candidates; they are not test evidence.

## 10. Assumptions and dependencies

1. The stated initial market is Tanzania; exact launch geography (Mainland, Zanzibar, or both) remains to be confirmed.
2. A customer segment will be selected after interviews and workflow observation.
3. Data access will be authorized by its owner and reviewed for applicable privacy requirements before collection or processing.
4. An initial analysis may use sample exports, but available systems and formats are unknown.
5. Revenue, cost, expense, margin, stock, and period definitions require accounting and customer agreement.
6. Current local POS/ERP products overlap with the proposed capabilities; build-versus-integrate remains open.

## 11. Open decisions / missing requirements

- Target segment, user/buyer, geography, and initial business size.
- Chosen decision workflow and the measurable outcome it should improve.
- Data sources, formats, volume, history, quality, export rights, and integrations.
- Agreed formulas for sales, cost, margin, profit, inventory velocity, and reorder suggestions.
- Supported language, devices, connectivity conditions, and offline behavior.
- Subscription model, price, billing, onboarding, support, and target acquisition channels.
- Data roles, consent/contract basis, retention, hosting, cross-border processing, and audit needs.
- Expected user count, record volumes, latency, availability, backup, RPO, and RTO.
- Accessibility and usability target; WCAG 2.2 AA is a candidate, not yet assessed against the chosen UI.

## 12. Approval gate

The project owner should approve the selected segment, first use case, data boundary, and these requirements before architecture design. Requirements with unresolved material assumptions must remain marked provisional and must not be implemented as if approved.
