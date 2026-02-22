"""Caso de uso - Marca - Single Responsibility."""
from app.domain.entities.marca import Marca
from app.domain.repositories.marca_repository import IMarcaRepository


class MarcaUseCase:
    """Orquesta las operaciones de negocio para Marcas."""

    def __init__(self, repository: IMarcaRepository) -> None:
        self._repository = repository

    def get_all(self) -> list[Marca]:
        """Obtiene todas las marcas."""
        return self._repository.get_all()

    def get_by_id(self, marca_id: int) -> Marca | None:
        """Obtiene una marca por ID."""
        return self._repository.get_by_id(marca_id)

    def create(self, nombre: str) -> Marca:
        """Crea una marca. Reutiliza si ya existe el nombre."""
        existente = self._repository.get_by_nombre(nombre)
        if existente:
            return existente
        return self._repository.create(Marca(id=None, nombre=nombre))

    def update(self, marca_id: int, nombre: str) -> Marca | None:
        """Actualiza una marca."""
        marca = self._repository.get_by_id(marca_id)
        if not marca:
            return None
        return self._repository.update(Marca(id=marca_id, nombre=nombre))

    def delete(self, marca_id: int) -> bool:
        """Elimina una marca."""
        return self._repository.delete(marca_id)
