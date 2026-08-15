from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models.entities import PaymentStatus


class CreatePaymentRequest(BaseModel):
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    currency: str = Field(min_length=3, max_length=3)
    reference: str = Field(min_length=8, max_length=80)

    @field_validator("currency")
    @classmethod
    def normalize_currency(cls, value: str) -> str:
        return value.upper()


class PaymentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    amount: Decimal
    currency: str
    status: PaymentStatus
    reference: str
    user_id: str
    created_at: datetime


class PaymentEnvelope(BaseModel):
    payment: PaymentResponse


class PaymentList(BaseModel):
    payments: list[PaymentResponse]

