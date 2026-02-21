"""Interfaz de repositorio Sucursal - Interface Segregation Principle."""
from abc import ABC, abstractmethod
from typing import Optional

from app.domain.entities.sucursal import Sucursal


class ISucursalRepository(ABC):
    """Contrato para persistencia de Sucursales."""

    @abstractmethod
    def get_by_id(self, sucursal_id: int) -> Optional[Sucursal]:
        """Obtiene una sucursal por ID."""
        ...

    @abstractmethod
    def get_all(self) -> list[Sucursal]:
        """Obtiene todas las sucursales."""
        ...

    @abstractmethod
    def get_by_nombre(self, nombre: str) -> Optional[Sucursal]:
        """Obtiene una sucursal por nombre."""
        ...

    @abstractmethod
    def create(self, sucursal: Sucursal) -> Sucursal:
        """Crea una nueva sucursal."""
        ...

    @abstractmethod
    def update(self, sucursal: Sucursal) -> Optional[Sucursal]:
        """Actualiza una sucursal existente."""
        ...

    @abstractmethod
    def delete(self, sucursal_id: int) -> bool:
        """Elimina una sucursal por ID."""
        ...
