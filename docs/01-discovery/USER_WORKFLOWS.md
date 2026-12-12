# User Workflow Hypotheses — Biashara Intelligence

**Status:** To validate in discovery  
**Prepared:** 12 December 2026

The supplied project input proposes these flows. They are not approved product requirements. Discovery should observe the real workflow before designing screens or APIs.

## Workflow A — Understand today’s performance

1. Owner chooses a business, branch, and time period.
2. System identifies which data is present, missing, duplicated, or delayed.
3. System shows a small set of agreed measures with definitions and source records.
4. Owner inspects a trend or exception and can drill into the underlying transactions.
5. Owner records or takes an action, then checks the result later.

**Questions:** What is the real decision? Is the period daily, weekly, or seasonal? What is “profit” to the owner? Do they trust the data? What does the report change?

## Workflow B — Assess stock and purchasing

1. User imports or captures product and stock records.
2. System reconciles sales, purchases, returns, and stock movements.
3. System flags potential stock-out, excess, or slow movement only when data quality permits.
4. User reviews the calculation and decides whether to reorder.

**Questions:** Are stock movements captured consistently? What units, variants, and supplier lead times matter? Does current POS software already provide this report? What is the cost of a false alert?

## Workflow C — Bring existing data into an analysis

1. Owner selects a source (CSV/spreadsheet or an existing system export).
2. System previews and validates fields before import.
3. Owner confirms mappings and resolves errors; invalid records are not silently dropped.
4. System shows data coverage and limits before presenting results.
5. Owner exports or shares an agreed report.

**Questions:** Which systems actually expose usable exports or APIs? Can owners safely provide data? How much manual cleanup is acceptable? Who supports mapping?

## Workflow D — Register business/users (only if the product needs accounts)

The concept proposes business registration, employee invitations, and role assignment. First verify whether the selected MVP needs multi-user access at all. If it does, determine who can view financial figures, edit data, import files, and manage users. Backend authorization and tenant isolation will be mandatory design topics.

## Workflow E — Predict future demand (deferred hypothesis)

1. Validate time series completeness and product identity.
2. Compare a simple baseline with a forecast model.
3. Show forecast range, history window, assumptions, and error.
4. Let the user review, not automatically place an order.

This workflow is out of the initial discovery commitment until a segment can provide adequate history and the baseline improves decisions. No accuracy claim is approved.
