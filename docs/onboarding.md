# PayFlow API Onboarding

PayFlow is organized around thin HTTP controllers, Zod request validation, and service modules that own business rules. New engineers should start with `src/app.ts`, then follow routes under `src/api/routes`, controllers under `src/api/controllers`, and services under `src/services`.

## Architectural Shape

- Controllers translate HTTP input and output only.
- Validation runs before controllers so malformed payloads do not reach services.
- Services own state transitions, audit events, and webhook side effects.
- Prisma is the database boundary.
- Redis is used for sliding-window rate limiting and webhook delivery queues.

## Known Context

The payment reference is unique and currently acts as the idempotency key. This was introduced after PAY-144 found duplicate charges during retry storms. The implementation returns the existing payment for a reused reference instead of creating a second row.

Audit logs are intentionally written during payment and refund workflows instead of as a generic middleware concern. Compliance review wanted domain-specific events with payloads that explain the state transition, not just HTTP request metadata.

Webhook delivery is intentionally asynchronous. The first implementation attempted immediate retries inside request handling and failed under partner outages. Redis queues made failure isolation explicit and easier to inspect.
