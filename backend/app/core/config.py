
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "SmartPrint Platform"

    APP_VERSION: str = "1.0.0"

    DATABASE_URL: str = ""

    SECRET_KEY: str = ""

    DEBUG: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
  
