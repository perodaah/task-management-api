from pydantic_settings import BaseSettings 
from functools import lru_cache

class Settings (BaseSettings):
    APP_ENV: str = "development"
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    AWS_REGION: str = "us-east-1"
    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    DYNAMODB_TABLE_NAME: str = "task-management"
    DYNAMODB_ENDPOINT_URL: str | None = None
    
    class Config:
        env_file = ".env"
        
        
@lru_cache
def get_settings() -> Settings:
    return Settings()

