"""Modelo SQLAlchemy para Usuarios."""
from sqlalchemy import Boolean, Column, Integer, String

from app.infrastructure.database.models.base import Base


class UserModel(Base):
    """Modelo de base de datos para usuarios."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
