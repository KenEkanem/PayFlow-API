from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from app.api.router import api_router
from app.core.config import settings
from app.core.exceptions import AppError
from app.db.redis import get_redis
from app.middleware.rate_limit import SlidingWindowRateLimitMiddleware


@asynccontextmanager
async def lifespan(_app: FastAPI):
    get_redis().ping()
    yield
    get_redis().close()


def create_app() -> FastAPI:
    app = FastAPI(
        title="PayFlow API",
        version="0.2.0",
        description="FastAPI payment processing microservice.",
        lifespan=lifespan,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(
        SlidingWindowRateLimitMiddleware,
        redis=get_redis(),
        window_seconds=settings.rate_limit_window_seconds,
        max_requests=settings.rate_limit_max_requests,
    )

    @app.exception_handler(AppError)
    async def app_error_handler(_request: Request, exc: AppError) -> JSONResponse:
        return JSONResponse(exc.status_code, {"error": exc.message, "code": exc.code})

    @app.exception_handler(IntegrityError)
    async def integrity_error_handler(_request: Request, _exc: IntegrityError) -> JSONResponse:
        return JSONResponse(409, {"error": "Resource already exists", "code": "UNIQUE_CONSTRAINT"})

    app.include_router(api_router)
    return app


app = create_app()

