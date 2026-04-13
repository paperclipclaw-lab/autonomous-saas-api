from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "AI Workflow API"
    VERSION: str = "1.0.0"
    DATABASE_URL: str = "postgresql://user:password@localhost/dbname"
    SECRET_KEY: str = "change-this-in-production-use-strong-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"

settings = Settings()
