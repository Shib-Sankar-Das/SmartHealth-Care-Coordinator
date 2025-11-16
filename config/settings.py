"""
Configuration settings for SmartHealth Care Coordinator.

This module manages all application configuration using environment variables
with sensible defaults.
"""

import os
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # API Configuration
    GEMINI_API_KEY: str
    GEMINI_MODEL: str = "gemini-2.5-flash-lite"
    
    # Application Settings
    APP_ENV: str = "development"
    LOG_LEVEL: str = "INFO"
    DEBUG: bool = False
    
    # Database Configuration
    DATABASE_URL: str = "sqlite:///./smarthealth.db"
    
    # Session Configuration
    SESSION_TIMEOUT_MINUTES: int = 30
    MAX_SESSION_HISTORY: int = 50
    
    # Agent Configuration
    MAX_AGENT_ITERATIONS: int = 10
    AGENT_TIMEOUT_SECONDS: int = 60
    ENABLE_CONTEXT_COMPACTION: bool = True
    
    # Memory Bank Configuration
    MEMORY_BANK_MAX_ENTRIES: int = 1000
    MEMORY_BANK_COMPACTION_THRESHOLD: int = 800
    
    # Observability
    ENABLE_LOGGING: bool = True
    ENABLE_TRACING: bool = True
    ENABLE_METRICS: bool = True
    LOG_FILE_PATH: str = "./logs/smarthealth.log"
    
    # Safety & Compliance
    ENABLE_SAFETY_CHECKS: bool = True
    REQUIRE_DRUG_INTERACTION_CHECK: bool = True
    AUDIT_LOG_RETENTION_DAYS: int = 365
    
    # Deployment
    PORT: int = 8080
    HOST: str = "0.0.0.0"
    WORKERS: int = 4
    
    # A2A Protocol
    ENABLE_A2A: bool = False
    A2A_AGENT_URL: str = "http://localhost:8001"
    A2A_AGENT_PORT: int = 8001
    
    # Feature Flags
    ENABLE_APPOINTMENT_AGENT: bool = True
    ENABLE_MEDICATION_AGENT: bool = True
    ENABLE_HEALTH_ADVISOR_AGENT: bool = True
    ENABLE_LAB_RESULTS_INTEGRATION: bool = False
    
    # Rate Limiting
    MAX_REQUESTS_PER_MINUTE: int = 60
    MAX_CONCURRENT_REQUESTS: int = 10
    
    # Email Notifications
    ENABLE_EMAIL_NOTIFICATIONS: bool = False
    SMTP_SERVER: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USERNAME: Optional[str] = None
    SMTP_PASSWORD: Optional[str] = None
    FROM_EMAIL: Optional[str] = None
    
    # SMS Notifications
    ENABLE_SMS_NOTIFICATIONS: bool = False
    TWILIO_ACCOUNT_SID: Optional[str] = None
    TWILIO_AUTH_TOKEN: Optional[str] = None
    TWILIO_PHONE_NUMBER: Optional[str] = None
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True
    
    def get_log_dir(self) -> Path:
        """Get the log directory path, creating it if necessary."""
        log_path = Path(self.LOG_FILE_PATH).parent
        log_path.mkdir(parents=True, exist_ok=True)
        return log_path


# Global settings instance
settings = Settings()
