# PAY-114 Add Validation Middleware

## Description

Introduce reusable request validation so malformed payment and auth requests are rejected before business logic.

## Acceptance Criteria

- Zod schemas exist for auth, payment, and refund requests.
- Route middleware returns `400` with validation details.
- Services no longer duplicate request-shape checks.

## Notes

This started as a quality improvement and later became a security requirement after SEC-008.

## Outcome

Validation middleware lives in `src/middleware/validation/validateRequest.ts`.
