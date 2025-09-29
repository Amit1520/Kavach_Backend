from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List

class Settings(BaseSettings):
    app_name: str = Field(default="Kavach")
    env: str = Field(default="development")
    secret_key: str
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 7

    database_url: str
    test_database_url: str | None = None

    backend_cors_origins: List[str] = Field(default_factory=list)

    redis_url: str = "redis://localhost:6379/0"
    rate_limit: str = "100/minute"

    admin_username: str = "admin"
    admin_password: str = "Admin@123"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

settings = Settings()

