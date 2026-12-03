"""Application configuration."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables or a .env file."""

    model_config = SettingsConfigDict(
        env_prefix="FABLE_",
        env_file=".env",
        extra="ignore",
    )

    app_name: str = "FABLE 6"
    environment: str = "development"
    log_level: str = "INFO"


settings = Settings()
