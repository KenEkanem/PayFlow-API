# ADR-001: PostgreSQL Over MongoDB

## Status

Accepted

## Context

The first payment API proposal used MongoDB because early prototypes stored flexible request payloads. As soon as we modeled payment state transitions, refunds, and audit trails, consistency became more important than document flexibility.

## Decision

Use PostgreSQL as the primary data store for PayFlow.

## Alternatives Considered

- MongoDB for flexible payment documents.
- DynamoDB for managed scale and simple key-value access.
- PostgreSQL with Prisma for relational integrity and migrations.

## Consequences

PostgreSQL gives us transactions around payment creation and audit logging, unique references for idempotency, and relational links between payments and refunds. We accept schema migration work as the cost of stronger consistency.
