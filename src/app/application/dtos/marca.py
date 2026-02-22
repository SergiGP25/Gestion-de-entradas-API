"""DTOs para Marca."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class MarcaCreate(BaseModel):
    """DTO para crear una marca."""

    nombre: str = Field(..., min_length=1, max_length=100)


class MarcaUpdate(BaseModel):
    """DTO para actualizar una marca."""

    nombre: str = Field(..., min_length=1, max_length=100)


class MarcaResponse(BaseModel):
    """DTO de respuesta para Marca."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    created_at: datetime | None = None
