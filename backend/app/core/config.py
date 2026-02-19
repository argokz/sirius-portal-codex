from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Sirius TGID API"
    api_prefix: str = "/api/v1"
    secret_key: str = "supersecret-change-me"
    access_token_expire_minutes: int = 1440
    database_url: str = "postgresql+psycopg://postgres:Danil228@localhost:5440/sirius_corp"
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"
    admin_email: str = "admin@itwin.kz"
    admin_password: str = "ChangeMe123!"
    admin_full_name: str = "Системный Администратор"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
