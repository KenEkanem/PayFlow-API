# ADR-002: Redis For Rate Limiting

## Status

Accepted

## Context

In-memory rate limiting worked during local development but failed once multiple API instances were considered. We needed request counting with TTLs that all instances could share.

## Decision

Use Redis sorted sets to implement sliding-window rate limiting.

## Alternatives Considered

- Per-process counters, rejected because counts diverge across instances.
- PostgreSQL counters, rejected because hot keys would add write pressure to the primary database.
- Redis sorted sets, accepted because atomic operations and expiry map well to this use case.

## Consequences

Redis becomes a required runtime dependency. The upside is predictable throttling across instances and easy tuning through environment variables.
