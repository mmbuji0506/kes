# Test Cases — Biashara Intelligence

Automated implementation is in `backend/core/tests.py`. The 21 listed scenarios are covered by 20 test methods because duplicate confirmation covers both the rejected and confirmed paths in one test.

| ID | Scenario | Expected result |
|---|---|---|
| TC-001 | Register with valid email/password/business name. | User, business, owner membership and session created. |
| TC-002 | Register with a weak password. | Request rejected; no user is created. |
| TC-003 | Mutate registration without CSRF. | Request rejected. |
| TC-004 | Logout while anonymous. | Request denied. |
| TC-005 | Preview a valid CSV. | Headers/sample/row count returned; no import persisted. |
| TC-006 | Upload unsupported extension. | Safe validation error. |
| TC-007 | Import a CSV containing an invalid date/amount. | Entire import rejected; no partial batch or records. |
| TC-008 | Import duplicate mapped rows without confirmation. | Conflict returned; no batch created. |
| TC-009 | Confirm duplicate mapped rows. | All rows retained and duplicate count recorded. |
| TC-010 | Upload identical bytes twice for a business. | Second upload rejected as conflict. |
| TC-011 | Request amount summary. | Currency-grouped source sum returned without a profit measure. |
| TC-012 | Request another tenant’s imports/summary. | Not found; data is not disclosed. |
| TC-013 | Viewer attempts import/delete. | Forbidden; records remain unchanged. |
| TC-014 | Owner deletes an import. | Batch/records deleted; audit event retained. |
| TC-015 | Use another business’s import ID with own business ID. | Not found. |
| TC-016 | List imports with `limit=1`. | Paginated envelope and correct next/previous links. |
| TC-017 | Use a date that is not `YYYY-MM-DD`. | Import is rejected without stored rows. |
| TC-018 | Provide an amount with more than 16 significant integer digits. | Import is rejected before persistence. |
| TC-019 | Submit an import without confirming authority to share the records. | Import is rejected with no data stored. |
| TC-020 | Request an explicit date period for a summary. | Only records inside that period are included and the period is returned. |
| TC-021 | Request invalid or longer-than-366-day summary periods. | Request is rejected with a safe date-range error. |
