import json

from redis import Redis
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.entities import WebhookEvent, WebhookStatus, WebhookType

WEBHOOK_QUEUE = "webhooks:delivery"


def enqueue_webhook(
    db: Session, redis: Redis, event_type: WebhookType, payload: dict
) -> WebhookEvent:
    event = WebhookEvent(event_type=event_type, payload=payload, status=WebhookStatus.PENDING)
    db.add(event)
    db.commit()
    db.refresh(event)
    redis.lpush(WEBHOOK_QUEUE, json.dumps({"webhook_event_id": event.id}))
    return event


def mark_webhook_attempt(db: Session, event: WebhookEvent, status: WebhookStatus) -> WebhookEvent:
    if status == WebhookStatus.FAILED:
        event.retry_count += 1
    event.status = (
        WebhookStatus.DEAD_LETTER
        if event.retry_count >= settings.webhook_max_retries
        else status
    )
    db.commit()
    db.refresh(event)
    return event
