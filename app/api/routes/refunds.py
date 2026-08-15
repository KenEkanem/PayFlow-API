from uuid import UUID

from fastapi import APIRouter, status

from app.api.dependencies import CurrentUser, DbSession
from app.db.redis import get_redis
from app.schemas.refund import CreateRefundRequest, RefundEnvelope
from app.services.refunds import create_refund, get_refund

router = APIRouter()


@router.post("", response_model=RefundEnvelope, status_code=status.HTTP_201_CREATED)
def create(data: CreateRefundRequest, db: DbSession, _user: CurrentUser) -> RefundEnvelope:
    return RefundEnvelope(refund=create_refund(db, get_redis(), data))


@router.get("/{refund_id}", response_model=RefundEnvelope)
def show(refund_id: UUID, db: DbSession, _user: CurrentUser) -> RefundEnvelope:
    return RefundEnvelope(refund=get_refund(db, str(refund_id)))

