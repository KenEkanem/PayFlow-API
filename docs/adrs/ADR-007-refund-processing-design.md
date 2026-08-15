# ADR-007: Refund Processing Design

## Status

Accepted

## Context

Support needed a refund workflow after customer requests increased. Refunds must be tied to successful payments and must not exceed the original payment amount.

## Decision

Model refunds as their own table related to payments. Refund creation validates payment existence, successful status, and amount before creating a refund and audit event.

## Alternatives Considered

- Store refund fields directly on the payment row.
- Treat refunds as negative payments.
- Create a dedicated refund model.

## Consequences

Refund history remains explicit and extensible. Partial refunds are easier to represent, but the service must enforce aggregate limits if multiple refunds are later allowed.
