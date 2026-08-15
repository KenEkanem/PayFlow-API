# SEC-008 Input Validation Standards

## Description

Security review found routes where malformed inputs could reach service logic.

## Acceptance Criteria

- Validation must execute before controllers and services.
- Schemas must normalize currency input.
- Tests must cover request schema behavior.

## Notes

This ticket upgraded PAY-114 from engineering cleanup to required security posture.

## Outcome

Routes compose `validateRequest` before controller handlers.
