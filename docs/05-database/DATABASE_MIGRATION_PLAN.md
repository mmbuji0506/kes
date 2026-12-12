# Database Migration Plan

- Django model migrations are version-controlled in `backend/core/migrations/`.
- Generate migrations from model changes and inspect generated SQL/schema before use.
- Run migrations against an isolated database in tests and staging before any production change.
- Back up production first; verify restore against the same migration sequence.
- Never use `--fake`, drop columns, or delete business data to resolve a migration issue without explicit authorization and a recovery plan.
- No production database has been configured or modified in this project.
