# PR-37 Move Validation Before Payment Processing

## Description

Moves request validation ahead of payment processing and normalizes currency before service calls.

## Discussion

Malformed requests were reaching business logic, especially around currency length and invalid references.

## Reviewer Comments

- "The service should not know about raw HTTP request shape."
- "Add tests for normalization because it is easy to regress."

## Approval Notes

Approved once Zod schemas were wired directly into routes.
