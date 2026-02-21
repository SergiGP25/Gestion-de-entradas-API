"""Caso de uso - Aspirante - Single Responsibility."""
from app.domain.entities.aspirante import Aspirante
from app.domain.repositories.aspirante_repository import IAspiranteRepository


class AspiranteUseCase:
    """Orquesta las operaciones de negocio para Aspirantes."""

    def __init__(self, repository: IAspiranteRepository) -> None:
        self._repository = repository

    def get_all(self) -> list[Aspirante]:
        """Obtiene todos los aspirantes."""
        return self._repository.get_all()

    def get_by_id(self, aspirante_id: int) -> Aspirante | None:
        """Obtiene un aspirante por ID."""
        return self._repository.get_by_id(aspirante_id)

    def create(self, nombre_completo: str) -> Aspirante:
        """Crea un aspirante."""
        return self._repository.create(Aspirante(id=None, nombre_completo=nombre_completo))

    def update(self, aspirante_id: int, nombre_completo: str) -> Aspirante | None:
        """Actualiza un aspirante."""
        aspirante = self._repository.get_by_id(aspirante_id)
        if not aspirante:
            return None
        return self._repository.update(
            Aspirante(id=aspirante_id, nombre_completo=nombre_completo)
        )

    def delete(self, aspirante_id: int) -> bool:
        """Elimina un aspirante."""
        return self._repository.delete(aspirante_id)
