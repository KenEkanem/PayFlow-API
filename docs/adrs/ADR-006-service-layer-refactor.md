# ADR-006: Service Layer Refactor

## Status

Accepted

## Context

Payment controllers were accumulating database calls, audit writes, and webhook side effects. That made the HTTP layer difficult to test and obscured the business workflow.

## Decision

Move payment, refund, audit, and webhook behavior into dedicated service modules.

## Alternatives Considered

- Keep logic in controllers until the API grew further.
- Add a generic repository layer.
- Extract services around domain workflows.

## Consequences

Controllers remain thin and service tests can focus on payment behavior. The tradeoff is a small increase in indirection for new engineers.
