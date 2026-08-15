# PAY-177 Webhook Reliability Improvements

## Description

Improve webhook delivery after partner outages caused request latency and dropped notifications.

## Acceptance Criteria

- Webhook events persist before delivery.
- Delivery jobs are queued in Redis.
- Failed attempts increment retry count.
- Events eventually move to a terminal failure state.

## Notes

The retry queue is intentionally simple for the demo. Production would add exponential backoff and tenant-specific endpoint configuration.

## Outcome

Webhook events now use PostgreSQL for durable state and Redis for queueing.
