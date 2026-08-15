from fastapi import APIRouter, status

from app.api.dependencies import CurrentUser, DbSession
from app.schemas.auth import AuthResponse, LoginRequest, ProfileResponse, RegisterRequest
from app.services.auth import login_user, register_user

router = APIRouter()


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def register(data: RegisterRequest, db: DbSession) -> AuthResponse:
    user, token = register_user(db, data)
    return AuthResponse(user=user, token=token)


@router.post("/login", response_model=AuthResponse)
def login(data: LoginRequest, db: DbSession) -> AuthResponse:
    user, token = login_user(db, data)
    return AuthResponse(user=user, token=token)


@router.get("/profile", response_model=ProfileResponse)
def profile(user: CurrentUser) -> ProfileResponse:
    return ProfileResponse(user=user)

