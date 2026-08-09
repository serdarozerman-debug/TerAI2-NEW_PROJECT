from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # App
    app_name: str = "TerAI2"
    app_version: str = "0.1.0"
    debug: bool = False
    
    # Database
    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/terai2"
    database_echo: bool = False
    
    # Redis
    redis_url: str = "redis://localhost:6379"
    
    # JWT
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    
    # LLM
    openai_api_key: Optional[str] = None
    openai_model: str = "gpt-4"
    
    # Whisper
    whisper_model: str = "base"
    
    # TTS
    elevenlabs_api_key: Optional[str] = None
    azure_speech_key: Optional[str] = None
    
    # CORS
    cors_origins: list = ["http://localhost:3000", "http://localhost:3001"]
    
    # Session
    session_timeout_minutes: int = 120
    max_concurrent_sessions: int = 10
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
