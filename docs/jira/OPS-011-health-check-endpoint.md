# OPS-011 Health Check Endpoint

## Description

Add health endpoints for container orchestration and operations visibility.

## Acceptance Criteria

- `/health` returns API liveness.
- `/health/ready` checks PostgreSQL and Redis.
- Readiness returns `503` when a dependency is unavailable.

## Notes

Ops requested a split between liveness and readiness so deploy automation would not restart healthy-but-not-ready containers.

## Outcome

Implemented in `healthController`.
