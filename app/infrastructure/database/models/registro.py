"""Modelo SQLAlchemy - Registro."""
from sqlalchemy import Column, DateTime, ForeignKey, Integer
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.infrastructure.database.models.base import Base


class RegistroModel(Base):
    """Modelo ORM para la tabla registros."""

    __tablename__ = "registros"

    id = Column(Integer, primary_key=True, autoincrement=True)
    marca_id = Column(Integer, ForeignKey("marcas.id"), nullable=False)
    sucursal_id = Column(Integer, ForeignKey("sucursales.id"), nullable=False)
    aspirante_id = Column(Integer, ForeignKey("aspirantes.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    marca = relationship("MarcaModel", backref="registros")
    sucursal = relationship("SucursalModel", backref="registros")
    aspirante = relationship("AspiranteModel", backref="registros")
