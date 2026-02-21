"""DTOs para Sucursal."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SucursalCreate(BaseModel):
    """DTO para crear una sucursal."""

    nombre: str = Field(..., min_length=1, max_length=100)


class SucursalUpdate(BaseModel):
    """DTO para actualizar una sucursal."""

    nombre: str = Field(..., min_length=1, max_length=100)


class SucursalResponse(BaseModel):
    """DTO de respuesta para Sucursal."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    created_at: datetime | None = None
