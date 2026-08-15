# PAY-151 Refund Workflow

## Description

Add a refund flow for successful payments.

## Acceptance Criteria

- `POST /refunds` creates a refund.
- Refunds require a successful payment.
- Refund amount cannot exceed payment amount.
- Refund creation generates audit and webhook events.

## Notes

Partial refunds are represented naturally by separate refund rows. Aggregate over-refund protection is marked as future work.

## Outcome

Refund workflow added with service-level checks.
