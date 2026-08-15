import time
import uuid

from fastapi import Request
from fastapi.responses import JSONResponse
from redis import Redis
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.responses import Response


class SlidingWindowRateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, redis: Redis, window_seconds: int, max_requests: int) -> None:
        super().__init__(app)
        self.redis = redis
        self.window_seconds = window_seconds
        self.max_requests = max_requests

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        now = time.time()
        subject = request.client.host if request.client else "unknown"
        key = f"payflow:rate:{subject}"
        try:
            pipeline = self.redis.pipeline()
            pipeline.zremrangebyscore(key, 0, now - self.window_seconds)
            pipeline.zadd(key, {f"{now}:{uuid.uuid4()}": now})
            pipeline.zcard(key)
            pipeline.expire(key, self.window_seconds)
            results = pipeline.execute()
            count = int(results[2])
        except Exception:
            return JSONResponse(
                status_code=503,
                content={"error": "Rate limit service unavailable", "code": "REDIS_UNAVAILABLE"},
            )
        headers = {
            "X-RateLimit-Limit": str(self.max_requests),
            "X-RateLimit-Remaining": str(max(self.max_requests - count, 0)),
        }
        if count > self.max_requests:
            return JSONResponse(
                status_code=429, content={"error": "Rate limit exceeded"}, headers=headers
            )
        response = await call_next(request)
        response.headers.update(headers)
        return response
