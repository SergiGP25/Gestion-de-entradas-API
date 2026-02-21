"""Implementación concreta del repositorio Aspirante - Liskov Substitution."""
from sqlalchemy.orm import Session

from app.domain.entities.aspirante import Aspirante
from app.domain.repositories.aspirante_repository import IAspiranteRepository
from app.infrastructure.database.models.aspirante import AspiranteModel


class AspiranteRepository(IAspiranteRepository):
    """Implementación SQLAlchemy del repositorio de Aspirantes."""

    def __init__(self, db: Session) -> None:
        self._db = db

    def get_by_id(self, aspirante_id: int) -> Aspirante | None:
        model = self._db.query(AspiranteModel).filter(AspiranteModel.id == aspirante_id).first()
        return self._to_entity(model) if model else None

    def get_all(self) -> list[Aspirante]:
        models = self._db.query(AspiranteModel).all()
        return [self._to_entity(m) for m in models]

    def create(self, aspirante: Aspirante) -> Aspirante:
        model = AspiranteModel(nombre_completo=aspirante.nombre_completo)
        self._db.add(model)
        self._db.commit()
        self._db.refresh(model)
        return self._to_entity(model)

    def update(self, aspirante: Aspirante) -> Aspirante | None:
        model = self._db.query(AspiranteModel).filter(AspiranteModel.id == aspirante.id).first()
        if not model:
            return None
        model.nombre_completo = aspirante.nombre_completo
        self._db.commit()
        self._db.refresh(model)
        return self._to_entity(model)

    def delete(self, aspirante_id: int) -> bool:
        model = self._db.query(AspiranteModel).filter(AspiranteModel.id == aspirante_id).first()
        if not model:
            return False
        self._db.delete(model)
        self._db.commit()
        return True

    @staticmethod
    def _to_entity(model: AspiranteModel) -> Aspirante:
        return Aspirante(
            id=model.id,
            nombre_completo=model.nombre_completo,
            created_at=model.created_at,
        )
