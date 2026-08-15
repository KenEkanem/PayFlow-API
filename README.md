# PayFlow API

PayFlow API is a FastAPI-based payment-processing microservice.

## Architecture

The Python service is organized by responsibility:

- `app/api`: FastAPI routers and request dependencies.
- `app/schemas`: Pydantic request and response contracts.
- `app/services`: authentication, payment, refund, and webhook business logic.
- `app/models` and `app/db`: SQLAlchemy entities, PostgreSQL sessions, and Redis access.
- `app/middleware`: Redis-backed sliding-window rate limiting.
- `app/workers`: the independently runnable webhook worker.
- `migrations`: Alembic database migrations.

The Docker Compose stack runs the API and webhook worker as separate services backed by PostgreSQL and Redis.

## Capabilities

- User registration, login, JWT profile lookup, and role support.
- Payment creation, listing, idempotency by reference, state transitions, and audit logging.
- Refund creation with payment-state and cumulative amount checks.
- Redis-backed rate limiting and webhook queue processing.
- PostgreSQL and Redis readiness checks.
- FastAPI-generated OpenAPI and Swagger documentation.

## Start the project

All setup, startup, migration, health-check, local-development, and shutdown instructions live in [Startup.md](Startup.md).

The recommended command is:

```bash
docker compose up --build -d
```

After startup, use <http://localhost:3000/docs> for Swagger UI and <http://localhost:3000/health/ready> for readiness.

