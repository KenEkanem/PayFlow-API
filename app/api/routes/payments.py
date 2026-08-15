from uuid import UUID

from fastapi import APIRouter, status

from app.api.dependencies import CurrentUser, DbSession
from app.schemas.payment import CreatePaymentRequest, PaymentEnvelope, PaymentList
from app.services.payments import create_payment, get_payment_for_user, list_payments

router = APIRouter()


@router.post("", response_model=PaymentEnvelope, status_code=status.HTTP_201_CREATED)
def create(data: CreatePaymentRequest, db: DbSession, user: CurrentUser) -> PaymentEnvelope:
    return PaymentEnvelope(payment=create_payment(db, user.id, data))


@router.get("", response_model=PaymentList)
def index(db: DbSession, user: CurrentUser) -> PaymentList:
    return PaymentList(payments=list_payments(db, user.id))


@router.get("/{payment_id}", response_model=PaymentEnvelope)
def show(payment_id: UUID, db: DbSession, user: CurrentUser) -> PaymentEnvelope:
    return PaymentEnvelope(payment=get_payment_for_user(db, str(payment_id), user.id))

