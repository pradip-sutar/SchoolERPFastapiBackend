# from pydantic import BaseSettings
from pydantic_settings import BaseSettings  # ✅ Correct for Pydantic v2


class Settings(BaseSettings):
    database_url: str  # Must match key in .env (i.e., DATABASE_URL)

    class Config:
        env_file = ".env"  # It will auto-load from .env file

settings = Settings()
