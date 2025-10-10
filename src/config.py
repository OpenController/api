from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # App
    APP_NAME: str = "OpenController API"
    APP_VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"
    DEBUG: bool = False
    
    # Domain & URLs (NO HARDCODED DOMAINS!)
    DOMAIN: str = "example.com"  # User sets this in .env
    API_URL: str = ""  # Will be constructed from DOMAIN
    
    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/opencontroller"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    CACHE_TTL: int = 3600  # 1 hour
    
    # Security
    SECRET_KEY: str = "CHANGE_THIS_IN_PRODUCTION"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # GitHub OAuth
    GITHUB_CLIENT_ID: str = ""
    GITHUB_CLIENT_SECRET: str = ""
    GITHUB_REDIRECT_URI: str = ""  # Constructed from DOMAIN
    
    # CORS - Dynamic based on domain
    CORS_ORIGINS: str = ""  # Comma-separated list
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 100
    UPLOAD_RATE_LIMIT_PER_HOUR: int = 10
    
    # Reputation System
    VOTE_UP_VALUE: int = 1
    VOTE_DOWN_VALUE: int = -1
    AUTO_APPROVE_REPUTATION: int = 100
    VERIFIED_CONTRIBUTOR_REPUTATION: int = 500
    
    # Cloudflare
    BEHIND_PROXY: bool = True
    TRUST_CLOUDFLARE: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = True
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Auto-construct URLs from DOMAIN if not explicitly set
        if not self.API_URL:
            self.API_URL = f"https://{self.DOMAIN}"
        
        if not self.GITHUB_REDIRECT_URI:
            self.GITHUB_REDIRECT_URI = f"{self.API_URL}/auth/github/callback"
        
        # Parse CORS origins
        if self.CORS_ORIGINS:
            self.ALLOWED_ORIGINS = [origin.strip() for origin in self.CORS_ORIGINS.split(",")]
        else:
            # Default CORS - allows localhost for development
            self.ALLOWED_ORIGINS = [
                self.API_URL,
                "http://localhost:3000",
                "http://localhost:8000"
            ]

settings = Settings()