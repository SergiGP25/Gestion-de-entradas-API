"""Interfaz de repositorio Registro - Interface Segregation Principle."""
from abc import ABC, abstractmethod
from typing import Optional

from app.domain.entities.registro import Registro


class IRegistroRepository(ABC):
    """Contrato para persistencia de Registros."""

    @abstractmethod
    def get_by_id(self, registro_id: int) -> Optional[Registro]:
        """Obtiene un registro por ID."""
        ...

    @abstractmethod
    def get_all(self) -> list[Registro]:
        """Obtiene todos los registros."""
        ...

    @abstractmethod
    def create(self, registro: Registro) -> Registro:
        """Crea un nuevo registro."""
        ...

    @abstractmethod
    def update(self, registro: Registro) -> Optional[Registro]:
        """Actualiza un registro existente."""
        ...

    @abstractmethod
    def delete(self, registro_id: int) -> bool:
        """Elimina un registro por ID."""
        ...
