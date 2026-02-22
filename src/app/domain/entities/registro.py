"""Entidad de dominio - Registro."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Registro:
    """Entidad Registro - Relación Marca, Sucursal, Aspirante."""

    id: Optional[int]
    marca_id: int
    sucursal_id: int
    aspirante_id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
