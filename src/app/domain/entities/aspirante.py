"""Entidad de dominio - Aspirante."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Aspirante:
    """Entidad Aspirante - Objeto de negocio sin dependencias externas."""

    id: Optional[int]
    nombre_completo: str
    created_at: Optional[datetime] = None
