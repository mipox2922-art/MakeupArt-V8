from functools import lru_cache

from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
        extra="ignore",
        env_ignore_empty=True,
    )

    # Application
    PROJECT_NAME: str = "MakeupArt V8"
    API_V1_STR: str = "/api/v1"

    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30

    # Database
    DATABASE_URL: str

    # CORS
    CORS_ORIGINS: str = "*"

    @computed_field
    @property
    def cors_origins_list(self) -> list[str]:
        """
        Returns the allowed CORS origins as a list.
        Supports:
        - *
        - http://localhost:3000,http://127.0.0.1:5173
        """
        origins = self.CORS_ORIGINS.strip()

        if origins == "*":
            return ["*"]

        return [
            origin.strip()
            for origin in origins.split(",")
            if origin.strip()
        ]


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()


settings = get_settings()
