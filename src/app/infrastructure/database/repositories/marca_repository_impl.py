"""Implementación concreta del repositorio Marca - Liskov Substitution."""
from sqlalchemy.orm import Session

from app.domain.entities.marca import Marca
from app.domain.repositories.marca_repository import IMarcaRepository
from app.infrastructure.database.models.marca import MarcaModel


class MarcaRepository(IMarcaRepository):
    """Implementación SQLAlchemy del repositorio de Marcas."""

    def __init__(self, db: Session) -> None:
        self._db = db

    def get_by_id(self, marca_id: int) -> Marca | None:
        model = self._db.query(MarcaModel).filter(MarcaModel.id == marca_id).first()
        return self._to_entity(model) if model else None

    def get_all(self) -> list[Marca]:
        models = self._db.query(MarcaModel).all()
        return [self._to_entity(m) for m in models]

    def get_by_nombre(self, nombre: str) -> Marca | None:
        model = self._db.query(MarcaModel).filter(MarcaModel.nombre == nombre).first()
        return self._to_entity(model) if model else None

    def create(self, marca: Marca) -> Marca:
        model = MarcaModel(nombre=marca.nombre)
        self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return self._to_entity(model)

    def update(self, marca: Marca) -> Marca | None:
        model = self._db.query(MarcaModel).filter(MarcaModel.id == marca.id).first()
        if not model:
            return None
        model.nombre = marca.nombre
        self._db.commit()
        self._db.refresh(model)
        return self._to_entity(model)

    def delete(self, marca_id: int) -> bool:
        model = self._db.query(MarcaModel).filter(MarcaModel.id == marca_id).first()
        if not model:
            return False
        self._db.delete(model)
        self._db.commit()
        return True

    @staticmethod
    def _to_entity(model: MarcaModel) -> Marca:
        return Marca(id=model.id, nombre=model.nombre, created_at=model.created_at)
