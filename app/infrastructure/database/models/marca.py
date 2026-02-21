"""Modelo SQLAlchemy - Marca."""
from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.sql import func

from app.infrastructure.database.models.base import Base


class MarcaModel(Base):
    """Modelo ORM para la tabla marcas."""

    __tablename__ = "marcas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False, unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
