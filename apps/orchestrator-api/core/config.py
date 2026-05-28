from __future__ import annotations

from pathlib import Path
from typing import Literal, Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


def _default_env_file() -> Path:
    """
    Resolve the monorepo root `.env` file location relative to this module:
    apps/orchestrator-api/core/config.py -> repo root/.env
    """

    return Path(__file__).resolve().parents[3] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=_default_env_file(),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --- PostgreSQL (shared monorepo env naming) ---
    POSTGRES_HOST: str = Field(default="localhost")
    POSTGRES_PORT: int = Field(default=5432)
    POSTGRES_DB: str = Field(default="ai_orch_os")
    POSTGRES_USER: str = Field(default="postgres")
    POSTGRES_PASSWORD: str = Field(default="changeme")
    POSTGRES_SSLMODE: str = Field(default="disable")

    # Derived (async SQLAlchemy / Alembic)
    DATABASE_URL: str = Field(
        default="",
        description="Async SQLAlchemy URL, derived from POSTGRES_* values if unset.",
    )

    # --- Redis ---
    REDIS_HOST: str = Field(default="localhost")
    REDIS_PORT: int = Field(default=6379)
    REDIS_DB: int = Field(default=0)
    REDIS_PASSWORD: str = Field(default="")

    # --- Qdrant ---
    QDRANT_URL: str = Field(default="http://localhost:6333")
    QDRANT_API_KEY: str = Field(default="")
    QDRANT_COLLECTION: str = Field(default="ai_orch_os")
    QDRANT_HOST: str = Field(default="localhost")
    QDRANT_PORT: int = Field(default=6333)

    # --- Vector store selection ---
    VECTOR_STORE_TYPE: Literal["pgvector", "qdrant"] = Field(default="pgvector")

    # --- General ---
    LOG_LEVEL: str = Field(default="INFO")
    SERVICE_NAME: str = Field(default="orchestrator-api")

    # --- Optional CORS control (kept permissive by default) ---
    CORS_ALLOW_ORIGINS: Optional[str] = Field(
        default="*",
        description="Comma-separated origins, or '*' to allow all.",
    )

    def model_post_init(self, __context: object) -> None:
        # If DATABASE_URL isn't provided, derive it deterministically from POSTGRES_*.
        if not self.DATABASE_URL:
            # Note: sslmode is included as a query param for asyncpg/libpq compatibility.
            self.DATABASE_URL = (
                f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
                f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
                f"?sslmode={self.POSTGRES_SSLMODE}"
            )


def get_settings() -> Settings:
    return Settings()

