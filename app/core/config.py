from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    DATABASE_URL: str
    DATABASE_URL_SYNC: str

    APP_NAME: str = 'API test'
    APP_VERSION: str = '0.1.0'
    DEBUG: bool = False

    class Config:
        env_file = '.env'
        case_sensitive = True
        extra = 'ignore'

@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()