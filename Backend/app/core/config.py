from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Stores application settings.

    Values are loaded from environment variables
    and the .env file.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # General application settings
    app_name: str = "Game Hub API"
    app_env: str = "development"
    debug: bool = False
    log_level: str = "INFO"

    # Database settings
    database_url: str
    test_database_url: str | None = None

    # Frontend settings
    frontend_origin: str = "http://localhost:3000"

    # Database debugging
    db_echo: bool = False


@lru_cache
def get_settings() -> Settings:
    """
    Create one settings object and reuse it.

    lru_cache avoids repeatedly reading the .env file.
    """
    return Settings()


settings = get_settings()