"""Interfaz de repositorio Aspirante - Interface Segregation Principle."""
from abc import ABC, abstractmethod
from typing import Optional

from app.domain.entities.aspirante import Aspirante


class IAspiranteRepository(ABC):
    """Contrato para persistencia de Aspirantes."""

    @abstractmethod
    def get_by_id(self, aspirante_id: int) -> Optional[Aspirante]:
        """Obtiene un aspirante por ID."""
        ...

    @abstractmethod
    def get_all(self) -> list[Aspirante]:
        """Obtiene todos los aspirantes."""
        ...

    @abstractmethod
    def create(self, aspirante: Aspirante) -> Aspirante:
        """Crea un nuevo aspirante."""
        ...

    @abstractmethod
    def update(self, aspirante: Aspirante) -> Optional[Aspirante]:
        """Actualiza un aspirante existente."""
        ...

    @abstractmethod
    def delete(self, aspirante_id: int) -> bool:
        """Elimina un aspirante por ID."""
        ...
