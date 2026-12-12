# API Security Policy — Biashara Intelligence

**Status:** Pilot policy; production review required

- Use same-origin Django sessions and CSRF protection; do not place session tokens in browser local storage.
- Require authentication for all business data; require server-side membership and role checks for each action.
- Limit anonymous authentication attempts and authenticated request volume using DRF throttles.
- Accept only bounded CSV uploads; parse as untrusted input without executing content; reject malformed structures and invalid field mappings.
- Validate types, lengths, date formats, decimal precision, currency codes, and row/column/file limits on the backend.
- Process imports atomically. Report duplicates and require user confirmation; preserve records as provided after confirmation.
- Avoid echoing uploaded data in logs or error messages. Store only mapped validated records and import metadata; raw files are not retained.
- Use generic login errors. Hash passwords through Django’s configured password hashers and apply validators at registration.
- Use secure, HTTP-only, SameSite cookies; set `Secure`, HTTPS redirect, HSTS, host and trusted-origin configuration in production.
- Keep secret values outside source control and outside client bundles.
- Maintain audit events for import creation and deletion.
- Before production: threat model, dependency scan, penetration test, privacy/legal review, backup restore test, and access-control review are required.
