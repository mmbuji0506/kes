# Database Backup Policy — Draft

Production backup frequency, encryption key ownership, retention duration, geographic placement, RPO, and RTO have not been approved. Do not claim recoverability until automated backups and a restore test have succeeded.

Candidate baseline before production: encrypted automated PostgreSQL backups, least-privilege backup credentials, separate backup access from application credentials, documented retention and deletion, and a restore rehearsal before launch and at an agreed recurring interval. Obtain owner approval for numeric RPO/RTO and data residency.
