# ADR-005: Audit Logging Requirements

## Status

Accepted

## Context

Payment actions require traceability for support, incident review, and compliance conversations. Generic access logs do not explain domain-level state changes.

## Decision

Every payment and refund action records an audit event with event name, entity type, entity id, payload, and timestamp.

## Alternatives Considered

- Use HTTP logs only.
- Emit audit events to a third-party stream only.
- Persist audit events in PostgreSQL next to transactional data.

## Consequences

Audit rows are queryable during support and incident response. The service layer must remain disciplined about writing events when state changes.
