# Entity Relationship Diagram

```mermaid
erDiagram
    AUTH_USER ||--o{ MEMBERSHIP : belongs
    BUSINESS ||--o{ MEMBERSHIP : has
    BUSINESS ||--o{ IMPORT_BATCH : owns
    AUTH_USER ||--o{ IMPORT_BATCH : created
    IMPORT_BATCH ||--o{ TRANSACTION_RECORD : contains
    BUSINESS ||--o{ AUDIT_EVENT : records
    AUTH_USER o|--o{ AUDIT_EVENT : acts

    BUSINESS {
        uuid id PK
        string name
        datetime created_at
    }
    MEMBERSHIP {
        uuid id PK
        uuid business_id FK
        int user_id FK
        string role
    }
    IMPORT_BATCH {
        uuid id PK
        uuid business_id FK
        int created_by_id FK
        string file_sha256
        string currency_code
        int row_count
        datetime created_at
    }
    TRANSACTION_RECORD {
        uuid id PK
        uuid import_batch_id FK
        int source_row_number
        date transaction_date
        decimal amount
        decimal quantity
        string product_name
        string branch_name
    }
    AUDIT_EVENT {
        uuid id PK
        uuid business_id FK
        int actor_id FK
        string action
        string target_id
        json metadata
        datetime created_at
    }
```
