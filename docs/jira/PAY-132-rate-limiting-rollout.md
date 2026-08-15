# PAY-132 Rate Limiting Rollout

## Description

Protect public API endpoints from accidental and abusive traffic spikes.

## Acceptance Criteria

- Redis-backed sliding-window limiter.
- Configurable window and request count.
- Rate-limit headers on responses.

## Notes

The team rejected in-process counters because staging ran multiple API containers.

## Outcome

Implemented as Express middleware using Redis sorted sets.
