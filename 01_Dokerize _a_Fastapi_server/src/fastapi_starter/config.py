from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI Starter"
    APP_ENV: str = "development"
    DEBUG: bool = False
    LOG_LEVEL: str = "DEBUG"

    model_config = SettingsConfigDict(
        env_file = "./.env",
        env_file_encoding = "utf-8",
        extra = "ignore"
    )

settings  = Settings()
