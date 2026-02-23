"""Modelos SQLAlchemy - Importar todos para que Base.metadata los registre."""
from app.infrastructure.database.models.base import Base
from app.infrastructure.database.models.marca import MarcaModel
from app.infrastructure.database.models.sucursal import SucursalModel
from app.infrastructure.database.models.aspirante import AspiranteModel
from app.infrastructure.database.models.registro import RegistroModel
from app.infrastructure.database.models.user import UserModel

__all__ = ["Base", "MarcaModel", "SucursalModel", "AspiranteModel", "RegistroModel", "UserModel"]
