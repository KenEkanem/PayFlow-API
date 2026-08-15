# AI Agent Context Injection

Use this file as a compact context bundle for AI agents working on PayFlow.

## High-Signal Decisions

- PostgreSQL is the source of truth because payment workflows need transactions.
- Redis is operational infrastructure for short-lived coordination, not permanent state.
- Validation must happen at the route boundary before controllers and services.
- Payment reference is the idempotency key for duplicate retry protection.
- Audit events are part of the payment domain, not generic logging.
- Webhooks are persisted first, then queued, so failed delivery does not erase intent.

## Useful Entry Points

- `src/app.ts` wires middleware and routes.
- `src/services/payment/paymentService.ts` owns payment creation and duplicate prevention.
- `src/services/refund/refundService.ts` owns refund eligibility.
- `src/middleware/rateLimit/slidingWindowRateLimit.ts` owns Redis throttling.
- `docs/adrs` explains the long-lived decisions.
