# PAY-144 Duplicate Payment Investigation

## Description

Investigate duplicate charges reported during client retry storms.

## Acceptance Criteria

- Identify duplicate creation path.
- Add a database-level uniqueness guarantee.
- Reused references must not create a second payment.

## Notes

The root cause was client retries after timeouts. The API treated each retry as a fresh payment request.

## Outcome

`Payment.reference` is unique and `createPayment` returns the existing record when the reference is reused.
