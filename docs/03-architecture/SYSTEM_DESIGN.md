# System Design — Biashara Intelligence

**Status:** Implemented pilot flow; production parameters remain open  
**Prepared:** 12 December 2026

## Request and processing flow

1. User authenticates and chooses an authorized business workspace.
2. User submits an allowed file or selects an approved integration.
3. API checks user permission, request limits, file type/size, and import idempotency.
4. File is placed in temporary staging; parser runs with resource and content safeguards.
5. Import module returns a preview and validation report before committing accepted records.
6. User confirms a mapping; backend validates again and commits an import transaction.
7. Analytics module runs an approved metric version against the accepted data.
8. API returns results with time range, units, source coverage, formula version, and limitations.
9. User may export the result subject to authorization and output-safety controls.

For the first pilot, whether steps 4–7 run synchronously or as a background job depends on actual file sizes and latency needs. Do not implement an unbounded synchronous upload. Set initial limits from measured pilot data before deployment.

## Data boundaries

- **Raw source file:** untrusted input. Retention is unresolved; prefer short-lived staging and delete it after processing unless an approved product need justifies retention.
- **Validated records:** only the minimum fields required by the chosen metric/workflow.
- **Derived result:** must retain source/import references, metric version, period, and quality status sufficient for explanation and reproduction.
- **Identity and membership:** isolate records by business; every query path must include and enforce the authorized business context.
- **Logs:** operational/security metadata only. Avoid raw rows, credentials, tokens, and unnecessary personal data.

## Failure handling

- Invalid file/type/size: reject before parsing and show a safe reason.
- Parse error: mark import failed, preserve no partial committed business data, and provide a user-actionable error without stack traces.
- Validation failures: return row/field errors; do not silently discard records.
- Duplicate submission: use an approved idempotency strategy or mark duplicate import for user review.
- Calculation error: fail the result closed; do not display stale/partial numbers as current.
- Authorization failure: deny access consistently and avoid confirming another tenant’s record existence.
- Export failure: report failure without exposing server paths or internal details.

## Transactions and consistency

Import confirmation and accepted-record persistence should be atomic. The derived result should refer to a committed import and a versioned metric definition. Corrections should create an auditable new import/version or explicit correction record according to the approved data policy; overwriting source history without trace is not acceptable.

## Operational observability

Capture request correlation IDs, import state/duration/row counts, validation error categories, calculation version/duration, authorization denials, and service health. Redact business data. Retention, alert thresholds, and incident workflow must be set in the deployment stage.

## Decisions still open

- Maximum upload size, row count, and analysis duration.
- Raw-file retention and deletion behavior.
- Which data rows/fields persist in PostgreSQL.
- Synchronous versus background import processing.
- Tenant identifier strategy and user identity provider.
- Whether exports include transaction-level data or only aggregates.
