# ADR-004: Webhook Retry Strategy

## Status

Accepted

## Context

Immediate webhook retries blocked request handling and amplified partner outages. When one partner endpoint slowed down, API latency climbed even for unrelated users.

## Decision

Persist webhook events in PostgreSQL and enqueue delivery jobs in Redis. Retry attempts update the database record and eventually move events to `DEAD_LETTER`.

## Alternatives Considered

- Inline delivery during payment completion.
- Cron polling only from PostgreSQL.
- Redis queue backed by persistent webhook event records.

## Consequences

Webhook delivery is observable and decoupled from the API request path. The Redis queue can lose transient jobs, but the database record remains the recovery source.
