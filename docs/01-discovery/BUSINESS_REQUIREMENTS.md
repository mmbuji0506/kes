# Business Requirements — Biashara Intelligence

**Status:** Discovery hypotheses; not approved requirements  
**Prepared:** 12 December 2026

These statements translate the concept into testable business needs. They are deliberately marked as hypotheses until validated with customers. They are not authorization to implement features.

| ID | Candidate business need | Why it matters | Evidence/status | Validation question |
|---|---|---|---|---|
| BR-001 | An owner can understand a specific business outcome (for example stock risk or product performance) from available business records. | Decision support has value only if it changes a real decision. | Hypothesis from project input; customer evidence not supplied. | Tell us about the last time you made this decision. What data did you use and what happened? |
| BR-002 | The product can use data businesses can actually provide in a repeatable, lawful way. | Analytics require consistent underlying data. | Unverified. FinScope reports only 12% of MSMEs receive digital customer payments and 28% are registered/licensed; neither is a direct measure of transaction-system use. [Source](https://www.fsdt.or.tz/wp-content/uploads/2026/12/FinScope-Tanzania-MSME-2026_Summary.pdf) | Which records exist today, in what format, at what grain, and can the owner export/share them? |
| BR-003 | The first use case provides value without requiring the owner to replace a working system unnecessarily. | Replacing POS/accounting creates migration and behavior-change costs. | Recommendation prompted by direct local alternatives; validate against actual incumbent usage. | What software, notebooks, spreadsheets, or service providers are used now? What would switching cost? |
| BR-004 | Financial and stock measures are traceable to source records and explain their assumptions. | Incorrect or opaque figures can cause harmful purchase and cash decisions. | Mandatory design principle from KES standards; accounting definitions and customer expectations are unknown. | Which source fields and accounting treatment do customers accept for each metric? |
| BR-005 | The service fits the buyer’s language, device, connectivity, and support context. | Adoption can fail when a tool is hard to use in the shop. | Candidate need. FinScope reports 88% phone use for business, but this does not establish smartphone/app preference, reliable data access, or language preference. | Which device, language, network conditions, and support channel are used during the task? |
| BR-006 | The buyer sees enough economic benefit to pay and continue paying. | Commercial viability cannot be inferred from business population size. | Unverified; no willingness-to-pay evidence. | What costly outcome is improved, who controls the budget, and will they accept a specific paid pilot price? |
| BR-007 | Business, employee, and customer data is handled with appropriate access controls and privacy practices. | The product may hold commercially sensitive and personal data. | Required by the engineering standards; exact roles, data controller/processor relationships, and obligations need legal review. Tanzania’s Personal Data Protection Act is in force. [PDPC Act](https://pdpc.go.tz/documents/3/PERSONAL_DATA_PROTECTION_ACT_2022.pdf?download=1) | Which personal data is actually needed, who can access it, and where will processing/storage occur? |

## Requirement boundaries

- No performance, availability, forecast accuracy, customer savings, or revenue target has been approved.
- “Profit” cannot be calculated from sales alone. Cost, discounts/returns, expense allocation, stock valuation, and accounting-period rules must be defined before such a metric is promised.
- Machine learning is not a business requirement. Establish a non-ML baseline and sufficient history before considering forecasts.
- These hypotheses will be converted to requirements only after discovery approval and evidence collection.
