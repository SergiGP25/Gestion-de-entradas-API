"""DTOs para Aspirante."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AspiranteCreate(BaseModel):
    """DTO para crear un aspirante."""

    nombre_completo: str = Field(..., min_length=1, max_length=200)


class AspiranteUpdate(BaseModel):
    """DTO para actualizar un aspirante."""

    nombre_completo: str = Field(..., min_length=1, max_length=200)


class AspiranteResponse(BaseModel):
    """DTO de respuesta para Aspirante."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre_completo: str
    created_at: datetime | None = None
