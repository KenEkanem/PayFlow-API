from fastapi import APIRouter

from app.api.routes import auth, health, payments, refunds

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(payments.router, prefix="/payments", tags=["payments"])
api_router.include_router(refunds.router, prefix="/refunds", tags=["refunds"])

