# Recommended MVP Scope — Biashara Intelligence

**Status:** Discovery recommendation, not approved build scope  
**Prepared:** 12 December 2026

## Recommendation

Run a no-build or low-code validation pilot before committing to a full SaaS MVP. The current proposal combines a record system, analytics, forecasting, alerts, imports, and business administration across several industries. That is too broad to validate value or data requirements efficiently.

## Candidate first workflow

Test one owner decision using a business’s existing permitted data. Candidate examples:

- Identify products with rising stock-out risk from recent sales and current stock.
- Explain which products/branches contribute most to sales and gross margin, if reliable cost data exists.
- Compare the owner’s actual report/reorder decision with an auditable analysis of the same period.

The customer interview should choose the workflow; these are examples only. Begin with a manual, secure analysis of anonymized sample exports or a simple prototype, and show source records, missing data, calculation rules, and uncertainty.

## Candidate must-have capabilities if the pilot is validated

1. Import one known source format with explicit field mapping and validation.
2. Report the covered period, rejected/duplicate/missing data, and source lineage.
3. Calculate only agreed metrics with versioned formulas and visible definitions.
4. Present a narrow, actionable decision view and drill through to evidence.
5. Export the results in a format owners can use.
6. Apply least-privilege access and tenant separation if business accounts are included.

These are tentative. Do not turn them into engineering tasks until the segment and source data are approved.

## Out of initial scope unless discovery proves otherwise

- Replacing POS, accounting, payroll, CRM, or inventory systems.
- Supporting all proposed verticals and all transaction types.
- Predictive ML, XGBoost, or claims of AI-generated business advice.
- Automated purchasing, credit scoring, lending, or financial recommendations.
- Bank/mobile-money integrations or payment processing.
- Broad custom dashboard builders and open-ended reporting.
- Complex multi-branch administration before a buyer demonstrates need.

## Minimum data to test (depends on decision)

For sales/product analysis: stable product ID, transaction timestamp, quantity, unit of measure, unit selling price, discount, return/cancellation status, and branch if relevant. For gross margin/reorder analysis, include trustworthy purchase cost or stock valuation and inventory movements. For net profit, include defined expenses and allocation rules. Sales alone cannot substantiate profit.

Before any forecast, establish history length, completeness, seasonality, lead time, missingness, item identity changes, and a simple baseline. If the records do not support the proposed calculation, show that limitation rather than fabricate or silently impute business data.

## Proposed validation gate

Proceed to a software MVP only when a selected segment provides repeatable access to adequate data, owners confirm a recurring high-cost decision not adequately served by incumbents, the analysis changes an observed decision, and a buyer accepts a paid pilot or provides another credible commitment. Define numeric thresholds with the project owner after the research plan and sample are agreed.
