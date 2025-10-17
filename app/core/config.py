from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import AnyHttpUrl


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)


    APP_NAME: str = "FastAPI Feature Starter"
    APP_ENV: str = "local"
    LOG_LEVEL: str = "INFO"


    DATABASE_URL: str = "sqlite:///./app.db"


    # Comma-separated list or '*'
    CORS_ORIGINS: str | None = "*"


    def cors_origin_list(self) -> List[str] | List[AnyHttpUrl] | None:
        if not self.CORS_ORIGINS:
            return None
        if self.CORS_ORIGINS.strip() == "*":
            return ["*"]
        return [o.strip() for o in self.CORS_ORIGINS.split(",") if o.strip()]


settings = Settings()