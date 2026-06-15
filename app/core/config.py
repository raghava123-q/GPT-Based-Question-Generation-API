"""
Core Configuration Module
========================
Centralized application configuration using Pydantic Settings.
Loads from environment variables and .env file with full validation.
"""

from functools import lru_cache
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    All settings can be overridden via .env file or environment variables.
    Sensitive values (API keys) are never logged or exposed.
    """

    # ── Gemini AI Configuration ──────────────────────────────────
    GEMINI_API_KEY: str = Field(
        default="",
        description="Google Gemini API key for LLM-based question generation"
    )
    GEMINI_MODEL: str = Field(
        default="gemini-2.0-flash",
        description="Gemini model identifier to use for generation"
    )

    # ── API Behavior ─────────────────────────────────────────────
    API_TIMEOUT_SECONDS: int = Field(
        default=10,
        ge=1,
        le=60,
        description="Timeout in seconds for Gemini API calls"
    )
    MAX_RETRIES: int = Field(
        default=3,
        ge=0,
        le=10,
        description="Maximum retry attempts on API failure"
    )
    RETRY_BASE_DELAY: float = Field(
        default=1.0,
        ge=0.1,
        le=10.0,
        description="Base delay in seconds for exponential backoff"
    )

    # ── Rate Limiting ────────────────────────────────────────────
    RATE_LIMIT: str = Field(
        default="30/minute",
        description="Rate limit per IP address (slowapi format)"
    )

    # ── Logging ──────────────────────────────────────────────────
    LOG_LEVEL: str = Field(
        default="INFO",
        description="Logging level: DEBUG, INFO, WARNING, ERROR, CRITICAL"
    )

    # ── Server ───────────────────────────────────────────────────
    HOST: str = Field(default="0.0.0.0", description="Server bind host")
    PORT: int = Field(default=8000, ge=1, le=65535, description="Server bind port")

    # ── Application Metadata ─────────────────────────────────────
    APP_NAME: str = "Question Generation API"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = (
        "Enterprise-grade AI-powered interview question generation service. "
        "Part of the AI Voice Interview System."
    )

    @property
    def is_gemini_configured(self) -> bool:
        """Check if Gemini API key is properly configured."""
        return bool(self.GEMINI_API_KEY and self.GEMINI_API_KEY != "your-gemini-api-key-here")

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": True,
        "extra": "ignore",
    }


@lru_cache()
def get_settings() -> Settings:
    """
    Cached settings singleton.
    
    Returns the same Settings instance across the application lifecycle,
    avoiding repeated .env file reads.
    """
    return Settings()
