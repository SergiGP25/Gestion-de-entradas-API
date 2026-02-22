"""Interfaz de repositorio Marca - Interface Segregation Principle."""
from abc import ABC, abstractmethod
from typing import Optional

from app.domain.entities.marca import Marca


class IMarcaRepository(ABC):
    """Contrato para persistencia de Marcas."""

    @abstractmethod
    def get_by_id(self, marca_id: int) -> Optional[Marca]:
        """Obtiene una marca por ID."""
        ...

    @abstractmethod
    def get_all(self) -> list[Marca]:
        """Obtiene todas las marcas."""
        ...

    @abstractmethod
    def get_by_nombre(self, nombre: str) -> Optional[Marca]:
        """Obtiene una marca por nombre."""
        ...

    @abstractmethod
    def create(self, marca: Marca) -> Marca:
        """Crea una nueva marca."""
        ...

    @abstractmethod
    def update(self, marca: Marca) -> Optional[Marca]:
        """Actualiza una marca existente."""
        ...

    @abstractmethod
    def delete(self, marca_id: int) -> bool:
        """Elimina una marca por ID."""
        ...
