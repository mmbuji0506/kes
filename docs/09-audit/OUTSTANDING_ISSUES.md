# Outstanding Issues

**Status:** Open; blocks production readiness

## Owner and customer decisions

- Approve or revise the proposed segment comparison and discovery plan.
- Select one repeated decision to validate; do not approve generic SME dashboards by default.
- Obtain interviews, observed workflows, and consented sample exports; record data readiness and cleanup effort.
- Compare the decision with current POS/accounting reports and manual alternatives.
- Test a concrete paid-pilot offer and record acceptance/rejection evidence.
- Approve the supported source format, data dictionary, and metric formulas only after this evidence.

## Engineering and operational gates

- Choose provider, region, app/database topology, trusted proxy behavior, and production domain.
- Decide HSTS duration and whether all subdomains can be HTTPS-only. Keep preload disabled absent explicit approval.
- Review the privacy basis, retention/deletion, backup expiry, processor locations, and data-subject/breach handling with qualified counsel.
- Promote the passing local Compose PostgreSQL migration/API suite to staging; run backup restore and deletion/expiry checks there.
- Complete SAST, container scanning, authorized dynamic testing, independent tenant-authorization review, and accessibility/performance checks.
- Define monitoring, incident response, access review, secret rotation, service ownership, and recovery objectives.
- Establish Git and CI so changes have reviewable history and repeatable checks.

## Product limitations that remain intentional

- No accounting revenue/profit metric, forecast, purchasing recommendation, POS capture, integrations, or automated action is implemented.
- No customer data should be used in this local pilot until privacy and legal gates are approved.
