# Project Risks — Biashara Intelligence

**Status:** Preliminary discovery risk register  
**Prepared:** 12 December 2026

Likelihood and impact are preliminary qualitative assessments, not measured probabilities.

| ID | Risk | Likelihood / impact | Mitigation and verification |
|---|---|---|---|
| R-001 | Assumed pain (profit visibility, stock, forecasting) is not costly or frequent enough for customers to pay to solve. | High / High | Conduct behavior-based interviews and observe recent decisions; seek a paid-pilot commitment, not positive opinions. |
| R-002 | Broad target segments produce an unfocused product and unaffordable support burden. | High / High | Select one segment and workflow from evidence; compare support and acquisition effort. |
| R-003 | Existing local POS/ERP vendors already solve the chosen need or can add it quickly. | High / High | Customer interviews, product demos, export testing, and explicit comparison of report quality and gaps. |
| R-004 | Customer records are absent, paper-based, incomplete, inconsistent, or inaccessible. | High / High | Inspect consented sample records before feature design; quantify cleanup time; pilot with a manual data-quality report. FinScope indicates low digital-payment use; secondary reporting of its findings says record keeping is often paper-based. |
| R-005 | “Profit” or inventory metrics are misleading because cost, returns, stock valuation, expenses, or time periods are not defined. | Medium / High | Agree accounting definitions with a qualified accountant and customers; reconcile to source records; expose formulas and caveats. |
| R-006 | Customers cannot justify recurring subscription prices in a market with low-cost competitors and micro enterprises. | High / High | Test a specific paid pilot and ongoing price; include onboarding, data cleanup, support, and payment friction in unit economics. |
| R-007 | Weak connectivity or device constraints interrupt data capture and use. | Medium / High | Validate actual work sites, devices, network, sync needs, and offline failure recovery before architecture selection. |
| R-008 | Sensitive business, employee, or customer information is exposed or processed without an adequate lawful basis. | Medium / High | Data minimization, consent/contract review, encryption, tenant isolation, audit logs, retention/deletion plan, and legal review under Tanzania’s Personal Data Protection Act. [PDPC Act](https://pdpc.go.tz/documents/3/PERSONAL_DATA_PROTECTION_ACT_2022.pdf?download=1) |
| R-009 | POS/receipt integration creates fiscal-device certification or tax obligations beyond the intended product scope. | Medium / High | Decide whether the product issues receipts or only analyzes exports; verify current requirements with TRA and counsel before designing POS integration. [Tax Administration (General) Regulations](https://www.trat.go.tz/uploads/documents/en-1691743987-en-1662107221-tax%20administration%20general%20regulations.pdf) |
| R-010 | Forecasts or recommendations cause a customer to overbuy, miss stock, or make a cash decision based on bad data. | Medium / High | Start with transparent baselines; show uncertainty and source coverage; never automate purchase decisions during MVP; monitor errors in an authorized pilot. |
| R-011 | Cloud storage or cross-border processing conflicts with applicable privacy obligations or customer expectations. | Medium / High | Map data flows and hosting locations; obtain qualified local legal advice before finalizing providers or transfers. |
| R-012 | Customer acquisition depends on high-touch training/support that erodes margins. | Medium / High | Measure setup time, training, support tickets, and renewal intent in a small paid pilot. |

## Highest-priority risks

R-001 through R-006 should be tested before architecture or implementation. R-008 and R-009 require legal/technical review before collecting production data or offering fiscal transaction functions.
