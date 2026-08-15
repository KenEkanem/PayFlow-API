# PayFlow API startup guide

This is the single source of truth for installing, starting, checking, and stopping PayFlow.

## Recommended: Docker Compose

Prerequisites: Docker Desktop (or Docker Engine with Compose).

1. Create the local environment file if it does not exist:

   ```powershell
   Copy-Item .env.example .env
   ```

   On macOS or Linux, use `cp .env.example .env`.

2. Build and start the API, webhook worker, PostgreSQL, and Redis:

   ```bash
   docker compose up --build -d
   ```

   The API container automatically runs `alembic upgrade head` before starting Uvicorn.

3. Confirm the service is running:

   ```bash
   docker compose ps
   curl http://localhost:3000/health
   curl http://localhost:3000/health/ready
   ```

4. Open the generated API documentation at <http://localhost:3000/docs>.

5. Follow logs when troubleshooting:

   ```bash
   docker compose logs -f api worker
   ```

6. Stop the stack without deleting database data:

   ```bash
   docker compose down
   ```

   To also delete the local PostgreSQL volume, explicitly run `docker compose down --volumes`.

## Local Python development

Prerequisites: Python 3.11 or newer, plus PostgreSQL and Redis. The dependency containers can be started with `docker compose up -d postgres redis`.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
Copy-Item .env.example .env
alembic upgrade head
uvicorn app.main:app --host 0.0.0.0 --port 3000 --reload
```

On macOS or Linux, activate with `source .venv/bin/activate` and copy the environment file with `cp .env.example .env`.

Run the webhook worker in a second activated terminal:

```bash
python -m app.workers.webhook
```

Run quality checks with:

```bash
docker compose up -d postgres
pytest
ruff check .
```

Tests create and reset an isolated `payflow_test` database in the `payflowapi-postgres`
container. They never use the application `payflow` database.

## Configuration

The service reads `.env`. Change `JWT_SECRET` to a strong secret outside local development.

| Variable | Default | Purpose |
| --- | --- | --- |
| `APP_ENV` | `development` | Runtime environment name |
| `PORT` | `3000` | Published API port |
| `DATABASE_URL` | local PayFlow PostgreSQL URL | SQLAlchemy database connection |
| `REDIS_URL` | `redis://localhost:6379/0` | Rate limiter and webhook queue |
| `JWT_SECRET` | local-only placeholder | JWT signing secret |
| `JWT_EXPIRES_MINUTES` | `60` | Access-token lifetime |
| `RATE_LIMIT_WINDOW_SECONDS` | `60` | Sliding rate-limit window |
| `RATE_LIMIT_MAX_REQUESTS` | `120` | Requests allowed per window and client |
| `WEBHOOK_MAX_RETRIES` | `5` | Attempts before dead-letter status |
