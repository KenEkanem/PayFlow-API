from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    port: int = 3000
    database_url: str = "postgresql+psycopg://payflow:payflow@localhost:5432/payflow"
    redis_url: str = "redis://localhost:6379/0"
    jwt_secret: str = Field(default="replace-this-in-local-dev", min_length=16)
    jwt_expires_minutes: int = 60
    rate_limit_window_seconds: int = 60
    rate_limit_max_requests: int = 120
    webhook_max_retries: int = 5

    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

