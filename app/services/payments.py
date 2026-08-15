from decimal import Decimal

from redis import Redis
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.exceptions import AppError
from app.models.entities import AuditLog, Payment, PaymentStatus, WebhookType
from app.schemas.payment import CreatePaymentRequest
from app.services.webhooks import enqueue_webhook


def create_payment(db: Session, user_id: str, data: CreatePaymentRequest) -> Payment:
    existing = db.scalar(select(Payment).where(Payment.reference == data.reference))
    if existing is not None:
        return existing

    payment = Payment(
        user_id=user_id,
        amount=data.amount,
        currency=data.currency,
        reference=data.reference,
        status=PaymentStatus.PROCESSING,
    )
    db.add(payment)
    db.flush()
    db.add(
        AuditLog(
            event="PAYMENT_CREATED",
            entity_type="Payment",
            entity_id=payment.id,
            payload={
                "amount": str(payment.amount),
                "currency": payment.currency,
                "reference": payment.reference,
            },
        )
    )
    db.commit()
    db.refresh(payment)
    return payment


def list_payments(db: Session, user_id: str) -> list[Payment]:
    query = select(Payment).where(Payment.user_id == user_id).order_by(Payment.created_at.desc())
    return list(db.scalars(query))


def get_payment_for_user(db: Session, payment_id: str, user_id: str) -> Payment:
    payment = db.scalar(
        select(Payment).where(Payment.id == payment_id, Payment.user_id == user_id)
    )
    if payment is None:
        raise AppError(404, "Payment not found", "PAYMENT_NOT_FOUND")
    return payment


def set_payment_status(
    db: Session, redis: Redis, payment_id: str, status: PaymentStatus, reason: str | None = None
) -> Payment:
    payment = db.get(Payment, payment_id)
    if payment is None:
        raise AppError(404, "Payment not found", "PAYMENT_NOT_FOUND")
    payment.status = status
    event = "PAYMENT_COMPLETED" if status == PaymentStatus.SUCCESS else "PAYMENT_FAILED"
    payload = {"reference": payment.reference}
    if reason:
        payload["reason"] = reason
    db.add(AuditLog(event=event, entity_type="Payment", entity_id=payment.id, payload=payload))
    db.commit()
    db.refresh(payment)
    webhook_type = (
        WebhookType.PAYMENT_SUCCESS
        if status == PaymentStatus.SUCCESS
        else WebhookType.PAYMENT_FAILED
    )
    enqueue_webhook(db, redis, webhook_type, {"payment_id": payment.id, **payload})
    return payment


def total_refunded(db: Session, payment_id: str) -> Decimal:
    from app.models.entities import Refund

    refunds = db.scalars(select(Refund).where(Refund.payment_id == payment_id))
    return sum((refund.amount for refund in refunds), Decimal("0"))
