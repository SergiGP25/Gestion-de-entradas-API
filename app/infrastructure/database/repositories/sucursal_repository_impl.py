"""Implementación concreta del repositorio Sucursal - Liskov Substitution."""
from sqlalchemy.orm import Session

from app.domain.entities.sucursal import Sucursal
from app.domain.repositories.sucursal_repository import ISucursalRepository
from app.infrastructure.database.models.sucursal import SucursalModel


class SucursalRepository(ISucursalRepository):
    """Implementación SQLAlchemy del repositorio de Sucursales."""

    def __init__(self, db: Session) -> None:
        self._db = db

    def get_by_id(self, sucursal_id: int) -> Sucursal | None:
        model = self._db.query(SucursalModel).filter(SucursalModel.id == sucursal_id).first()
        return self._to_entity(model) if model else None

    def get_all(self) -> list[Sucursal]:
        models = self._db.query(SucursalModel).all()
        return [self._to_entity(m) for m in models]

    def get_by_nombre(self, nombre: str) -> Sucursal | None:
        model = self._db.query(SucursalModel).filter(SucursalModel.nombre == nombre).first()
        return self._to_entity(model) if model else None

    def create(self, sucursal: Sucursal) -> Sucursal:
        model = SucursalModel(nombre=sucursal.nombre)
        self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return self._to_entity(model)

    def update(self, sucursal: Sucursal) -> Sucursal | None:
        model = self._db.query(SucursalModel).filter(SucursalModel.id == sucursal.id).first()
        if not model:
            return None
        model.nombre = sucursal.nombre
        self._db.commit()
        self._db.refresh(model)
        return self._to_entity(model)

    def delete(self, sucursal_id: int) -> bool:
        model = self._db.query(SucursalModel).filter(SucursalModel.id == sucursal_id).first()
        if not model:
            return False
        self._db.delete(model)
        self._db.commit()
        return True

    @staticmethod
    def _to_entity(model: SucursalModel) -> Sucursal:
        return Sucursal(id=model.id, nombre=model.nombre, created_at=model.created_at)
