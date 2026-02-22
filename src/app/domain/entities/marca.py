"""Entidad de dominio - Marca."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Marca:
    """Entidad Marca - Objeto de negocio sin dependencias externas."""

    id: Optional[int]
    nombre: str
    created_at: Optional[datetime] = None
