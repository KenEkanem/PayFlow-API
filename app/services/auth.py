from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import AppError
from app.core.security import create_access_token, hash_password, verify_password
from app.models.entities import User
from app.schemas.auth import LoginRequest, RegisterRequest


def register_user(db: Session, data: RegisterRequest) -> tuple[User, str]:
    user = User(email=data.email.lower(), password=hash_password(data.password), role=data.role)
    db.add(user)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise AppError(409, "Resource already exists", "UNIQUE_CONSTRAINT") from exc
    db.refresh(user)
    return user, create_access_token(user_id=user.id, email=user.email, role=user.role.value)


def login_user(db: Session, data: LoginRequest) -> tuple[User, str]:
    user = db.scalar(select(User).where(User.email == data.email.lower()))
    if user is None or not verify_password(data.password, user.password):
        raise AppError(401, "Invalid credentials", "INVALID_CREDENTIALS")
    return user, create_access_token(user_id=user.id, email=user.email, role=user.role.value)

