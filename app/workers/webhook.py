import json
import logging
import time

from app.db.redis import get_redis
from app.db.session import SessionLocal
from app.models.entities import WebhookEvent, WebhookStatus
from app.services.webhooks import WEBHOOK_QUEUE, mark_webhook_attempt

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def process_next_webhook() -> WebhookEvent | None:
    redis = get_redis()
    item = redis.rpop(WEBHOOK_QUEUE)
    if item is None:
        return None
    webhook_event_id = json.loads(item)["webhook_event_id"]
    with SessionLocal() as db:
        event = db.get(WebhookEvent, webhook_event_id)
        if event is None:
            return None
        try:
            logger.info("Delivering webhook %s %s", event.event_type.value, event.id)
            return mark_webhook_attempt(db, event, WebhookStatus.DELIVERED)
        except Exception:
            redis.lpush(WEBHOOK_QUEUE, item)
            return mark_webhook_attempt(db, event, WebhookStatus.FAILED)


def run() -> None:
    logger.info("Webhook worker started")
    while True:
        if process_next_webhook() is None:
            time.sleep(1)


if __name__ == "__main__":
    run()

