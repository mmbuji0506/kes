# Database Design — Biashara Intelligence

**Status:** Implemented pilot schema; extend only through reviewed migrations

## Entities

| Entity | Purpose | Key constraints |
|---|---|---|
| Business | Tenant/workspace boundary. | UUID primary key; business name required. |
| Membership | User-to-business relationship and role. | Unique `(business, user)`; role is owner, analyst, or viewer. |
| ImportBatch | File digest, source filename, selected header-to-field mapping, currency, import counts, actor, and timestamp. | UUID primary key; unique `(business, file_sha256)`; non-null business/user references. |
| TransactionRecord | Selected validated fields from a CSV row. | UUID key; FK to batch; source row, date, amount; indexed by batch/date and product. |
| AuditEvent | Import lifecycle action record. | UUID key; business FK; actor may become null; action and target retained. |

## Data minimization and lifecycle

Raw uploaded files are streamed/read in memory with a 2 MiB cap and are not persisted. Only mapped fields (`date`, `amount`, optional `quantity`, `product`, `branch`) and import metadata are stored. Deleting an import cascades to its records; a separate audit event retains the deletion target and summary metadata.

Retention periods for active business data and audit events, account deletion, export, and backup expiry remain to be approved before production data use.

## Numeric and currency handling

Amounts and quantities use decimal values, with up to four fractional digits and sixteen integer digits. Currency is a three-letter code per import. The pilot does not convert currency or reconcile mixed-currency amounts into one total.

## Tenant integrity

Every import belongs to one business and every record belongs to one import. Queries first prove the requesting user is a member of the business. Import lookups also constrain the record by that same business. Review every future endpoint for object-level isolation.

## Migrations and operations

- Django migrations are the schema source of truth.
- Never edit a production schema manually or add destructive migrations without explicit approval.
- Backups, restore tests, RPO/RTO, retention, and production role separation are still open operational work.
