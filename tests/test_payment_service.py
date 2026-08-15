from app.models.entities import AuditLog, User
from app.schemas.payment import CreatePaymentRequest
from app.services.payments import create_payment


def test_payment_reference_is_idempotent(db):
    user = User(email="user@example.com", password="hash")
    db.add(user)
    db.commit()
    first = create_payment(
        db,
        user.id,
        CreatePaymentRequest(amount=50, currency="usd", reference="ORDER-123456"),
    )
    second = create_payment(
        db,
        user.id,
        CreatePaymentRequest(amount=50, currency="USD", reference="ORDER-123456"),
    )
    assert second.id == first.id
    assert db.query(AuditLog).count() == 1


def test_currency_is_normalized():
    payment = CreatePaymentRequest(amount=10, currency="ngn", reference="ORDER-654321")
    assert payment.currency == "NGN"

