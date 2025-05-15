from pydantic_settings import BaseSettings  # ✅ Correct for Pydantic v2
from dotenv import load_dotenv
load_dotenv()

class Settings(BaseSettings):
    database_url: str  # Must match key in .env (i.e., DATABASE_URL)

    class Config:
        env_file = ".env"  # It will auto-load from .env file

settings = Settings()

if not settings.database_url:
    print("Warning: DATABASE_URL is not set in the environment variable or .env file")