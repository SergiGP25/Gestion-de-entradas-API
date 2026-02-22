"""DTOs para Registro."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class RegistroCreate(BaseModel):
    """DTO para crear un registro."""

    marca_id: int = Field(..., gt=0)
    sucursal_id: int = Field(..., gt=0)
    aspirante_id: int = Field(..., gt=0)


class RegistroUpdate(BaseModel):
    """DTO para actualizar un registro."""

    marca_id: int = Field(..., gt=0)
    sucursal_id: int = Field(..., gt=0)
    aspirante_id: int = Field(..., gt=0)


class RegistroResponse(BaseModel):
    """DTO de respuesta para Registro (solo IDs)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    marca_id: int
    sucursal_id: int
    aspirante_id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None


class RegistroDetailResponse(BaseModel):
    """DTO de respuesta para Registro con datos expandidos."""

    id: int
    marca_id: int
    sucursal_id: int
    aspirante_id: int
    marca_nombre: str
    sucursal_nombre: str
    aspirante_nombre: str
    created_at: datetime | None = None
    updated_at: datetime | None = None
