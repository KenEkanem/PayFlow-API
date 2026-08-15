from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models.entities import RefundStatus


class CreateRefundRequest(BaseModel):
    payment_id: str
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)


class RefundResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    payment_id: str
    amount: Decimal
    status: RefundStatus
    created_at: datetime


class RefundEnvelope(BaseModel):
    refund: RefundResponse

