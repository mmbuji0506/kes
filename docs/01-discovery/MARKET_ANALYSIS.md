# Market Analysis — Biashara Intelligence

**Status:** Preliminary desk research; customer demand not validated  
**Prepared:** 12 December 2026

## Market context

The FinScope Tanzania MSME 2026 survey estimates 5.76 million business owners operating 7.2 million MSMEs; 95.1% have fewer than five employees, and 49.5% are rural. It interviewed 7,823 owners across Mainland Tanzania and Zanzibar. These figures establish a large, heterogeneous business-owning population, not the size of the paying software market. [FinScope Tanzania MSME 2026 Survey Brief](https://www.fsdt.or.tz/wp-content/uploads/2026/12/FinScope-Tanzania-MSME-2026_Summary.pdf)

The same brief reports that 88% use a phone for business, 26% go online, 77% use mobile money, and 12% receive digital payments from customers. This supports testing mobile and low-connectivity workflows, while raising a data-readiness concern for transaction-level BI. Phone use is not equivalent to smartphone use, regular connectivity, digital bookkeeping, or ability to export data.

FinScope also says 61% need a business loan and 3 in 4 owners rely on the business as their only personal income source. This points to financial pressure and possible demand for better decisions, but does not demonstrate that analytics software addresses the problem or that owners will pay for it.

The National Bureau of Statistics’ 2025 Comprehensive Enterprise Survey covered registered establishments employing at least five people, excluding establishments with more than 50% government ownership. It counted 36,228 establishments in its survey scope, including 13,314 in wholesale/retail and 5,962 in accommodation/food services. This is useful for a more formal-business view, but excludes the under-five-employee micro cohort that dominates FinScope, so it must not be used as the total target-market count. [NBS Comprehensive Enterprise Survey 2025](https://www.nbs.go.tz/uploads/statistics/documents/en-1792068336-Comprehensive%20Enterprise%20Survey%20Report%202025.pdf)

## Need evidence: what is known and unknown

**Known from supplied concept:** product owner believes owners struggle with profitability, inventory, demand, purchasing, cash flow, and trends. The source explicitly says these are unverified hypotheses.

**Desk-research support:** the population is large; most businesses are micro; formal registration and digital merchant payment rates are limited; phones are widely used for business. A secondary account of the FinScope report says 41% keep business records and that 90% of those records are paper-based. Treat that recordkeeping detail as secondary until confirmed in the primary report. [TanzaniaInvest summary of FinScope MSME 2026](https://www.tanzaniainvest.com/finance/fsdt-finscope-msme-2026)

**Not established:** prevalence or cost of bad stock/profit decisions; use of Excel/POS by the target segment; accuracy of existing reports; willingness to pay; retention; customer acquisition cost; sector-level addressable counts; or the value of forecasts. No market-size revenue estimate is justified from available evidence.

## Customer segments to compare

| Segment | Potential decision to test | Potential advantage | Main uncertainty |
|---|---|---|---|
| Multi-location retail/wholesale | Branch, product, and stock comparisons | More records and a clearer buyer may support analytics | Incumbent systems already offer multi-branch reports; need to prove a gap |
| Single-location retail | Reorder, slow stock, margin, daily cash | Large population and direct owner access | Records may be paper/incomplete; low price ceiling and support burden |
| Pharmacy | Stock availability and expiry/turnover | SKU and replenishment decisions may be costly | Regulated workflows, batch/expiry, integrations, and specialized incumbents |
| Hardware | Units, variants, quotations, stock, credit | Operational complexity may justify control tools | Strong vertical POS competition; product catalog and unit handling complexity |
| Restaurants/food | Ingredient use, waste, menu performance | Potential recurring purchase decisions | Recipe, wastage, and point-of-sale data may be hard to reconcile |

Do not choose a segment from total business counts alone. Select based on observed pain severity, data availability, repeated decisions, willingness to pay, reachability, and support cost.

## Alternatives and market structure

Likely alternatives include paper/ledger records, spreadsheets, WhatsApp or mobile-money statements, accountant/bookkeeper support, POS systems, accounting packages, and integrated ERP tools. Their prevalence and satisfaction by segment remain unknown. Several Tanzania-facing vendors already provide product-level sales, stock, debt, expense, reports, mobile money, offline operation, or multi-branch functions. [Competitor Analysis](COMPETITOR_ANALYSIS.md)

Therefore, a generic “dashboard for SMEs” is not a demonstrated market gap. The strongest candidate wedge is a clearly measured decision improvement across data a customer already has, such as combining permitted exports across tools and explaining a stock or cash decision. This remains only a candidate: competing systems already advertise reports and analytics.

## Commercial assessment

**Current conclusion: commercially plausible, unproven, and crowded at the operational-software layer.** Population scale does not equal software demand. Low digital payment uptake and the secondary recordkeeping result create a real cold-start risk: the product may need to digitize data before it can analyze it, while local competitors bundle both at low prices.

No TAM/SAM/SOM or revenue forecast is prepared because the addressable segment, buyer conversion, price, and churn evidence are missing. Public competitor prices are useful anchors, not proof of willingness to pay.

## Discovery research plan

1. Choose two contrasting segments (recommended: multi-location retailers/wholesalers with digital records and single-location retailers with mostly manual records).
2. Interview owners and the people entering/reconciling data. Ask for recent examples, not opinions about a proposed app.
3. With consent, observe the sales close, stock count/reorder, and monthly performance review. Record systems, data formats, cleanup, time, error, and consequence.
4. Test the same narrow decision using anonymized historical data; compare with the owner’s current method and incumbent reports.
5. Present a specific paid pilot offer and ask for a real commitment or rejection reason. Do not treat “sounds useful” as willingness to pay.
6. Compare acquisition and onboarding effort, data access, support requirements, and recurring value across segments.

## Source limits

Public vendor pages describe vendor-claimed features; they are not independent product evaluations. The FinScope survey is population-level evidence, not product research. More primary field work and access to detailed survey tables are needed before choosing a segment or forecasting demand.
