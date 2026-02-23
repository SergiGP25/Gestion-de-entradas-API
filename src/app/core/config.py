"""Configuración de la aplicación - Principio: Single Responsibility."""
from functools import lru_cache
from typing import Optional

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configuración centralizada de la aplicación."""

    # API
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Sistema de Registros - Marca, Sucursal, Aspirante"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str = "sqlite:///./registros.db"

    # CORS
    CORS_ORIGINS: list[str] = ["*"]

    # Security
    SECRET_KEY: str = "your-secret-key-here"  # In production, use a strong secret
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache
def get_settings() -> Settings:
    """Retorna instancia cacheada de configuración (Singleton)."""
    return Settings()
