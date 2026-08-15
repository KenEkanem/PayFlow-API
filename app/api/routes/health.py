from fastapi import APIRouter, Response, status
from sqlalchemy import text

from app.api.dependencies import DbSession
from app.db.redis import get_redis

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "payflow-api"}


@router.get("/health/ready")
def ready(db: DbSession, response: Response) -> dict:
    checks = {"postgres": False, "redis": False}
    try:
        db.execute(text("SELECT 1"))
        checks["postgres"] = True
    except Exception:
        pass
    try:
        checks["redis"] = bool(get_redis().ping())
    except Exception:
        pass
    is_ready = all(checks.values())
    if not is_ready:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {"status": "ready" if is_ready else "not_ready", "checks": checks}

