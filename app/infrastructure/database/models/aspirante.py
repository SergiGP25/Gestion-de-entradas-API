"""Modelo SQLAlchemy - Aspirante."""
from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.sql import func

from app.infrastructure.database.models.base import Base


class AspiranteModel(Base):
    """Modelo ORM para la tabla aspirantes."""

    __tablename__ = "aspirantes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre_completo = Column(String(200), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
