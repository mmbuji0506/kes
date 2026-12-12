# API Error Conventions

**Status:** Implemented pilot convention

## Envelope

```json
{
  "error": {
    "code": "invalid_request",
    "message": "One or more request fields are invalid.",
    "details": {"field": ["Reason"]}
  }
}
```

Clients should use `code` for stable behavior and show a safe `message`. `details` is for field-level correction and must not be treated as trusted HTML.

## Common status codes

| Status | Meaning |
|---:|---|
| 400 | Invalid input or credentials; response does not expose internals. |
| 401 | Authentication required. |
| 403 | Authenticated user lacks permission or CSRF check failed. |
| 404 | Resource missing or outside the user’s business membership. |
| 409 | Duplicate file, or duplicate rows require explicit confirmation. |
| 429 | Rate limit exceeded. |
| 500 | Unexpected server error; callers receive no stack trace. |

## Import-specific codes

`file_required`, `data_authorization_required`, `unsupported_file`, `file_too_large`, `empty_file`, `invalid_encoding`, `invalid_content`, `missing_header`, `too_many_columns`, `blank_header`, `duplicate_headers`, `no_data_rows`, `too_many_rows`, `column_count_mismatch`, `malformed_csv`, `required_mapping_missing`, `invalid_mapping`, `invalid_currency`, `row_validation_failed`, `duplicate_rows_confirmation_required`, and `file_already_imported`.

Summary date filters use `invalid_date_range` for malformed dates or ranges exceeding 366 inclusive days.

## Security behavior

- Error messages avoid disclosing server paths, stack traces, other tenants’ data, or credentials.
- Row validation reports source row and field but does not echo raw sensitive values.
- Rate-limit and authorization failures are handled consistently.
