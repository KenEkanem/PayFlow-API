# PR-14 Replace MongoDB Proposal With PostgreSQL

## Description

Replaces the original document-store proposal with PostgreSQL and relational schema planning.

## Discussion

Payment state transitions, refunds, and audit records need transactional guarantees. Reviewers agreed that flexible payload storage was less important than consistency.

## Reviewer Comments

- "Please call out idempotency and unique references in the ADR."
- "We should avoid using MongoDB just because the first payloads look document-shaped."

## Approval Notes

Approved after ADR-001 documented the tradeoff and Prisma was selected for migrations.
