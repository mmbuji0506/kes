# Access Control Matrix — Pilot

| Resource / action | Anonymous | Owner | Analyst | Viewer |
|---|---:|---:|---:|---:|
| Register or sign in | Allowed (throttled, CSRF protected) | — | — | — |
| View current user/business memberships | Denied | Own memberships | Own memberships | Own memberships |
| List imports and read sample records | Denied | Own business | Own business | Own business |
| Preview CSV | Denied | Own business | Own business | Denied |
| Create import | Denied | Own business | Own business | Denied |
| Read amount summaries | Denied | Own business | Own business | Own business |
| Delete import | Denied | Own business | Denied | Denied |
| Access another business by UUID | Denied | Denied | Denied | Denied |

Backend checks are authoritative. The UI’s hidden/visible controls do not replace API permission checks. Membership creation for additional users is not implemented in the pilot.
