# PR-49 Webhook Retries Moved To Redis Queue

## Description

Moves webhook retry handling out of the request path and into a Redis-backed delivery queue.

## Discussion

Immediate retries failed under production-like load and made unrelated API requests slower when partner endpoints were unavailable.

## Reviewer Comments

- "Persist webhook events before queueing so we can recover."
- "Dead-letter behavior should be visible from the database."

## Approval Notes

Approved after retry count and terminal `DEAD_LETTER` status were added.
