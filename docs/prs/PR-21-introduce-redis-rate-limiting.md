# PR-21 Introduce Redis Rate Limiting

## Description

Adds Redis-backed sliding-window rate limiting middleware.

## Discussion

The team wanted atomic counters and TTL support without adding write pressure to PostgreSQL.

## Reviewer Comments

- "Make window size and request limit configurable."
- "Use a shared store so staging behaves like production."

## Approval Notes

Approved with environment-driven configuration and response headers.
