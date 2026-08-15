from redis import Redis
from sqlalchemy.orm import Session

from app.core.exceptions import AppError
from app.models.entities import AuditLog, Payment, PaymentStatus, Refund, RefundStatus, WebhookType
from app.schemas.refund import CreateRefundRequest
from app.services.payments import total_refunded
from app.services.webhooks import enqueue_webhook


def create_refund(db: Session, redis: Redis, data: CreateRefundRequest) -> Refund:
    payment = db.get(Payment, data.payment_id)
    if payment is None:
        raise AppError(404, "Payment not found", "PAYMENT_NOT_FOUND")
    if payment.status != PaymentStatus.SUCCESS:
        raise AppError(409, "Only successful payments can be refunded", "PAYMENT_NOT_REFUNDABLE")
    if data.amount + total_refunded(db, payment.id) > payment.amount:
        raise AppError(400, "Refund amount exceeds payment amount", "REFUND_AMOUNT_EXCEEDS_PAYMENT")

    refund = Refund(payment_id=payment.id, amount=data.amount, status=RefundStatus.PENDING)
    db.add(refund)
    db.flush()
    db.add(
        AuditLog(
            event="REFUND_CREATED",
            entity_type="Refund",
            entity_id=refund.id,
            payload={"payment_id": payment.id, "amount": str(data.amount)},
        )
    )
    db.commit()
    db.refresh(refund)
    enqueue_webhook(
        db, redis, WebhookType.REFUND_CREATED, {"refund_id": refund.id, "payment_id": payment.id}
    )
    return refund


def get_refund(db: Session, refund_id: str) -> Refund:
    refund = db.get(Refund, refund_id)
    if refund is None:
        raise AppError(404, "Refund not found", "REFUND_NOT_FOUND")
    return refund

