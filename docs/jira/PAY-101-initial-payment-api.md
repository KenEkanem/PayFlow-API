# PAY-101 Initial Payment API

## Description

Create the first payment API surface so clients can submit a payment amount, currency, and reference.

## Acceptance Criteria

- `POST /payments` accepts amount, currency, and reference.
- Payment records persist in PostgreSQL.
- Authenticated users can list and retrieve their payments.

## Notes

The first implementation used controller-level database calls. This became difficult to maintain once audit logging and webhook delivery were added.

## Outcome

Delivered in January. Later refactored into `paymentService` as part of ADR-006.
