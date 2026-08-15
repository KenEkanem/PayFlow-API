# Architecture Notes

## System Boundaries

PayFlow treats PostgreSQL as the source of truth for users, payments, refunds, audit logs, and webhook event records. Redis is an operational dependency for short-lived coordination: rate-limit windows and webhook delivery work queues.

## Drift Watchlist

- The OpenAPI spec must stay aligned with Zod schemas. Kortex drift detection should compare `docs/openapi.yaml` against `src/api/schemas`.
- Audit events are string constants today. If event volume grows, promote them to a shared enum to reduce typo risk.
- Refund authorization is intentionally minimal in the demo. A production version would verify ownership and tenant boundaries more aggressively.
- Webhook endpoints and signing secrets are not modeled. The current worker demonstrates queue mechanics only.

## Knowledge Debt

The most fragile knowledge lives in the payment service. It encodes why reference uniqueness prevents duplicate charges and why audit rows are written inside the transaction. Losing that context would make future refactors risky.
