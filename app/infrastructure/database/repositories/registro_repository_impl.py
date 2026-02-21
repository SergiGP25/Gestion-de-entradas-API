"""Implementación concreta del repositorio Registro - Liskov Substitution."""
from sqlalchemy.orm import Session

from app.domain.entities.registro import Registro
from app.domain.repositories.registro_repository import IRegistroRepository
from app.infrastructure.database.models.registro import RegistroModel


class RegistroRepository(IRegistroRepository):
    """Implementación SQLAlchemy del repositorio de Registros."""

    def __init__(self, db: Session) -> None:
        self._db = db

    def get_by_id(self, registro_id: int) -> Registro | None:
        model = self._db.query(RegistroModel).filter(RegistroModel.id == registro_id).first()
        return self._to_entity(model) if model else None

    def get_all(self) -> list[Registro]:
        models = self._db.query(RegistroModel).all()
        return [self._to_entity(m) for m in models]

    def create(self, registro: Registro) -> Registro:
        model = RegistroModel(
            marca_id=registro.marca_id,
            sucursal_id=registro.sucursal_id,
            aspirante_id=registro.aspirante_id,
        )
        self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return self._to_entity(model)

    def update(self, registro: Registro) -> Registro | None:
        model = self._db.query(RegistroModel).filter(RegistroModel.id == registro.id).first()
        if not model:
            return None
        model.marca_id = registro.marca_id
        model.sucursal_id = registro.sucursal_id
        model.aspirante_id = registro.aspirante_id
        self._db.commit()
        self._db.refresh(model)
        return self._to_entity(model)

    def delete(self, registro_id: int) -> bool:
        model = self._db.query(RegistroModel).filter(RegistroModel.id == registro_id).first()
        if not model:
            return False
        self._db.delete(model)
        self._db.commit()
        return True

    @staticmethod
    def _to_entity(model: RegistroModel) -> Registro:
        return Registro(
            id=model.id,
            marca_id=model.marca_id,
            sucursal_id=model.sucursal_id,
            aspirante_id=model.aspirante_id,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )
