"""Esquemas Pydantic para Usuarios y Tokens."""
from typing import Optional
from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    """Base para esquemas de usuario."""
    username: str
    email: EmailStr


class UserCreate(UserBase):
    """Esquema para creación de usuario."""
    password: str


class UserResponse(UserBase):
    """Esquema para respuesta de usuario."""
    id: int
    is_active: bool

    class Config:
        from_attributes = True


class Token(BaseModel):
    """Esquema para el token de acceso."""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Esquema para los datos contenidos en el token."""
    username: Optional[str] = None
