# Project Brief — Biashara Intelligence

**Status:** Discovery draft for review  
**Version:** 0.1  
**Prepared:** 12 December 2026  
**Owner:** Kwetu Electronic Arts Company Limited  
**Market stated in the project input:** Tanzania  
**Project stage:** Concept / pre-development

## Summary

Biashara Intelligence is a proposed business intelligence and decision-support service for Tanzanian small and medium-sized businesses. The concept is to help owners use sales, purchasing, expense, and inventory records to understand performance and make better operating decisions.

The problem is plausible, but the supplied concept labels it as a hypothesis and there is not yet customer interview, willingness-to-pay, or product usage evidence. The market is also not empty: local vendors already advertise POS, inventory, accounting, reporting, mobile money, and some forecasting or AI features. The project should validate a narrow customer and workflow before choosing whether to build analytics over existing systems, operational software, or neither.

## Problem statement (hypothesis)

Some business owners may collect or hold business records but lack a reliable, timely way to answer questions such as:

- Which products and branches contribute to cash and margin?
- Which stock needs replenishing, and when?
- Are sales, expenses, and purchases producing a sustainable result?
- What action should the owner take, and how reliable is that recommendation?

These are research questions, not verified customer findings. National survey data establishes a large and diverse business-owning population, but does not prove that owners experience these exact problems or will pay for BI software.

## Intended users and segments

The project input proposes retail shops, mini-supermarkets, wholesalers, pharmacies, restaurants and food businesses, hardware businesses, and multi-branch operators. Likely user roles include owners, managers, accountants, sales staff, inventory staff, and administrators. This is too broad for an initial product decision. Segment ranking and role permissions remain to be validated.

## Proposed product direction

The initial direction is a multi-tenant SaaS product that may provide performance dashboards, sales and inventory analytics, financial summaries, data import/export, alerts, and forecasts. No feature is approved for implementation at this stage. An analytics layer that works with existing records is a candidate to test; a new all-in-one POS would enter an already populated category and would increase data-capture, support, and tax-integration scope.

## Evidence and constraints

- FinScope Tanzania MSME 2026 estimates 5.76 million business owners operating 7.2 million MSMEs; it reports 95.1% have fewer than five employees. This indicates scale and heterogeneity, not the addressable market or paying demand. [FinScope Tanzania MSME 2026 Survey Brief](https://www.fsdt.or.tz/wp-content/uploads/2026/12/FinScope-Tanzania-MSME-2026_Summary.pdf)
- The same survey reports 88% use a phone for business, 26% go online, and 12% receive digital customer payments. These figures make low-friction mobile workflows worth testing, but do not establish internet availability at the moment of use or willingness to adopt a SaaS product. [FinScope Tanzania MSME 2026 Survey Brief](https://www.fsdt.or.tz/wp-content/uploads/2026/12/FinScope-Tanzania-MSME-2026_Summary.pdf)
- Local products advertise overlapping operational and reporting capabilities at low monthly prices; see [Competitor Analysis](COMPETITOR_ANALYSIS.md).
- No application repository, customer data, interviews, validated business requirements, or approved architecture has been supplied. The preferred technologies in the concept are candidates, not decisions.

## Discovery recommendation

Do not begin application implementation yet. Compare two narrow hypotheses through customer interviews and observed workflows:

1. Multi-location retailers or wholesalers that already have POS/spreadsheet records and need better cross-source decisions.
2. Single-location retailers with weak records who may need a small amount of structured capture before analytics are useful.

Use anonymized examples or owner-provided exports only with explicit permission. Test the actual decision, current workaround, data availability, outcome value, and a real priced pilot offer. If interviewees mainly need accurate daily sales/stock capture, the concept is an operational system rather than a BI layer; if they already get useful reports from incumbents, the proposed BI product needs a different wedge.

## Key decisions still open

- First target segment, geography, and business-size band.
- Whether the product reads from existing POS/accounting systems or captures transactions itself.
- Which single decision the first release should improve.
- How to calculate and label revenue, cost of goods sold, margin, and profit.
- Data import sources and minimum viable data quality.
- Pricing, onboarding/support model, and buyer.
- Whether a no-code/concierge pilot is sufficient to validate value.

## Approval gate

This brief is a discovery draft. Review it alongside the remaining files in this folder. Requirements engineering should begin only after the project owner accepts the discovery direction and resolves the material open questions.
