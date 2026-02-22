"""Entidad de dominio - Sucursal."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Sucursal:
    """Entidad Sucursal - Objeto de negocio sin dependencias externas."""

    id: Optional[int]
    nombre: str
    created_at: Optional[datetime] = None
