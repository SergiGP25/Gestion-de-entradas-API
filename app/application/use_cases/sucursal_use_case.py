"""Caso de uso - Sucursal - Single Responsibility."""
from app.domain.entities.sucursal import Sucursal
from app.domain.repositories.sucursal_repository import ISucursalRepository


class SucursalUseCase:
    """Orquesta las operaciones de negocio para Sucursales."""

    def __init__(self, repository: ISucursalRepository) -> None:
        self._repository = repository

    def get_all(self) -> list[Sucursal]:
        """Obtiene todas las sucursales."""
        return self._repository.get_all()

    def get_by_id(self, sucursal_id: int) -> Sucursal | None:
        """Obtiene una sucursal por ID."""
        return self._repository.get_by_id(sucursal_id)

    def create(self, nombre: str) -> Sucursal:
        """Crea una sucursal. Reutiliza si ya existe el nombre."""
        existente = self._repository.get_by_nombre(nombre)
        if existente:
            return existente
        return self._repository.create(Sucursal(id=None, nombre=nombre))

    def update(self, sucursal_id: int, nombre: str) -> Sucursal | None:
        """Actualiza una sucursal."""
        sucursal = self._repository.get_by_id(sucursal_id)
        if not sucursal:
            return None
        return self._repository.update(Sucursal(id=sucursal_id, nombre=nombre))

    def delete(self, sucursal_id: int) -> bool:
        """Elimina una sucursal."""
        return self._repository.delete(sucursal_id)
