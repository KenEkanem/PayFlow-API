"""Create PayFlow tables."""

import sqlalchemy as sa
from alembic import op

revision = "20260622_0001"
down_revision = None
branch_labels = None
depends_on = None

role = sa.Enum("user", "admin", name="role")
payment_status = sa.Enum("PENDING", "PROCESSING", "SUCCESS", "FAILED", name="paymentstatus")
refund_status = sa.Enum("PENDING", "SUCCESS", "FAILED", name="refundstatus")
webhook_type = sa.Enum("PAYMENT_SUCCESS", "PAYMENT_FAILED", "REFUND_CREATED", name="webhooktype")
webhook_status = sa.Enum("PENDING", "DELIVERED", "FAILED", "DEAD_LETTER", name="webhookstatus")


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("email", sa.String(255), nullable=False),
        sa.Column("password", sa.String(255), nullable=False),
        sa.Column("role", role, nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_users_email", "users", ["email"], unique=True)
    op.create_table(
        "payments",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("amount", sa.Numeric(12, 2), nullable=False),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column("status", payment_status, nullable=False),
        sa.Column("reference", sa.String(80), nullable=False, unique=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_payments_user_created", "payments", ["user_id", "created_at"])
    op.create_table(
        "refunds",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("payment_id", sa.String(36), sa.ForeignKey("payments.id"), nullable=False),
        sa.Column("amount", sa.Numeric(12, 2), nullable=False),
        sa.Column("status", refund_status, nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_refunds_payment_id", "refunds", ["payment_id"])
    op.create_table(
        "audit_logs",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("event", sa.String(80), nullable=False),
        sa.Column("entity_type", sa.String(80), nullable=False),
        sa.Column("entity_id", sa.String(36), nullable=False),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_audit_entity", "audit_logs", ["entity_type", "entity_id"])
    op.create_index("ix_audit_event_created", "audit_logs", ["event", "created_at"])
    op.create_table(
        "webhook_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("event_type", webhook_type, nullable=False),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column("status", webhook_status, nullable=False),
        sa.Column("retry_count", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_webhook_status_created", "webhook_events", ["status", "created_at"])


def downgrade() -> None:
    op.drop_table("webhook_events")
    op.drop_table("audit_logs")
    op.drop_table("refunds")
    op.drop_table("payments")
    op.drop_table("users")
    webhook_status.drop(op.get_bind())
    webhook_type.drop(op.get_bind())
    refund_status.drop(op.get_bind())
    payment_status.drop(op.get_bind())
    role.drop(op.get_bind())
