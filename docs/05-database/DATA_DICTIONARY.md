# Data Dictionary — Biashara Intelligence

**Status:** Pilot schema reference

## ImportBatch

| Field | Type | Meaning | Notes |
|---|---|---|---|
| `id` | UUID | Import identifier. | Primary key. |
| `business_id` | UUID FK | Owning business. | Tenant boundary. |
| `created_by_id` | User FK | Importing user. | Protected from deletion while batches remain. |
| `original_filename` | Text (255) | Sanitized basename. | No raw file path. |
| `file_sha256` | 64-char hex | Digest of exact uploaded bytes. | Supports same-business duplicate-upload prevention. |
| `field_mapping` | JSON object | User-confirmed source header to pilot field mapping. | Stores headers/field names only; no raw cell values. |
| `currency_code` | 3-char text | User-selected currency label for amount values. | No exchange-rate conversion. |
| `row_count` | Positive integer | Number of validated records stored. | Includes confirmed duplicate records. |
| `duplicate_row_count` | Positive integer | Count of repeated normalized mapped records. | All are retained after confirmation. |
| `blank_row_count` | Positive integer | Empty data rows reported and excluded. | Count retained for traceability. |
| `created_at` | Timestamp | Import creation time. | Timezone-aware. |

## TransactionRecord

| Field | Type | Meaning | Notes |
|---|---|---|---|
| `import_batch_id` | UUID FK | Source import. | Cascades when owner deletes the import. |
| `source_row_number` | Positive integer | Source CSV physical line index reported by the parser. | Header is row 1; quoted multiline values can span physical lines. |
| `transaction_date` | Date | User-mapped date. | Strict `YYYY-MM-DD`. |
| `amount` | Decimal(20,4) | User-mapped amount value. | Meaning is not inferred. |
| `quantity` | Nullable Decimal(20,4) | Optional user-mapped quantity. | No unit conversion. |
| `product_name` | Text (160) | Optional product label. | Source text as mapped. |
| `branch_name` | Text (160) | Optional branch label. | Source text as mapped. |

## Membership roles

`owner` can manage imports including deletion; `analyst` can preview/import and read; `viewer` can read. Roles are evaluated by backend operations.
