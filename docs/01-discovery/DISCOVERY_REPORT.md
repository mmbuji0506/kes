# Discovery Report — Biashara Intelligence

**Status:** Draft for human review  
**Prepared:** 12 December 2026  
**Scope:** Concept review and public desk research; no customer interviews, product tests, or application code

## Executive finding

Biashara Intelligence addresses a plausible need in a large Tanzanian MSME population, but the supplied concept is not yet evidence of a viable product. The market is not empty: Tanzania-facing products already combine POS, inventory, accounting or financial summaries, reports, mobile-money support, and multi-branch management. Several advertise prices around TSh 15,000–25,000 per month.

**Recommendation: continue discovery, do not start application implementation yet.** Challenge the current “all industries, capture + BI + forecasting” scope. Validate whether one segment has a decision problem that existing tools do not solve, whether the business has usable data for it, and whether a buyer will pay. If data capture is the primary unmet need, reconsider whether this is a vertical operational product rather than a BI overlay. If incumbent reports are adequate or customers will not pay, change or stop the direction.

## What the evidence supports

- The FinScope Tanzania MSME 2026 brief estimates 5.76 million owners and 7.2 million MSMEs; 95.1% of MSMEs have fewer than five employees. The survey interviewed 7,823 owners across Mainland Tanzania and Zanzibar. This supports a large potential population, not a software addressable market. [FinScope survey brief](https://www.fsdt.or.tz/wp-content/uploads/2026/12/FinScope-Tanzania-MSME-2026_Summary.pdf)
- The brief reports that 88% use a phone for business, 26% go online, 77% use mobile money, and 12% receive digital customer payments. Design assumptions about smartphone access, connectivity, and digital records still need field validation. [FinScope survey brief](https://www.fsdt.or.tz/wp-content/uploads/2026/12/FinScope-Tanzania-MSME-2026_Summary.pdf)
- A desk scan found local alternatives advertising significant overlap. SmartBiashara and ninoPOS list starter plans at TSh/TZS 15,000 per month; MDSPro displays TZS 25,000 per month. [SmartBiashara](https://erp.smartbiashara.com/pricing), [ninoPOS](https://ninopos.com/pricing), [MDSPro](https://mdspro.co.tz/)
- Tanzania’s Personal Data Protection Act is in force. The planned product may process commercially sensitive and personal records; data minimization, access control, retention, and processing location require early design attention and legal review. [Personal Data Protection Commission](https://pdpc.go.tz/about-us/)

## What remains unproven

No primary customer research was possible from the materials supplied. We do not know which segment experiences the strongest pain, what data it holds, whether current POS/accounting tools are used or trusted, the cost of the problem, software willingness to pay, buyer/acquisition channel, or whether customers will share records. The supplied project description explicitly treats its problem list as hypotheses.

Public vendor feature pages are marketing claims, not independent quality assessments. The competitor scan is an initial sample, not a complete landscape. No market revenue estimate is justified. The NBS 2025 enterprise survey’s registered-establishment frame starts at five employees, so it does not represent the under-five micro segment that dominates FinScope. [NBS CES 2025](https://www.nbs.go.tz/uploads/statistics/documents/en-1792068336-Comprehensive%20Enterprise%20Survey%20Report%202025.pdf)

## Recommended next discovery work

1. Approve two comparison cohorts: (a) multi-location retailers/wholesalers already using digital records and (b) single-location retailers relying mainly on paper/manual records.
2. Interview owners plus staff who record sales/stock; observe a real close/reorder/reporting task.
3. Request anonymized sample exports only with permission. Measure record completeness, mapping/cleanup effort, and whether an insight changes a decision.
4. Compare the same need against at least three incumbent products and current workarounds.
5. Test a concrete paid pilot offer and price; record reasons for acceptance/rejection.
6. Return with an evidence-backed segment, workflow, data contract, and explicit go/change/stop recommendation.

## Deliverables in this pack

- [Project Brief](PROJECT_BRIEF.md)
- [Business Requirements](BUSINESS_REQUIREMENTS.md)
- [Product Vision](PRODUCT_VISION.md)
- [User Persona Hypotheses](USER_PERSONAS.md)
- [User Workflow Hypotheses](USER_WORKFLOWS.md)
- [Market Analysis](MARKET_ANALYSIS.md)
- [Competitor Analysis](COMPETITOR_ANALYSIS.md)
- [Recommended MVP Scope](MVP_SCOPE.md)
- [Project Risks](PROJECT_RISKS.md)

## Gate

Discovery is ready for owner review, not for implementation. Please approve or correct the proposed segment comparison and research plan. Per the supplied engineering workflow, do not proceed to requirements engineering until this discovery direction is approved.
