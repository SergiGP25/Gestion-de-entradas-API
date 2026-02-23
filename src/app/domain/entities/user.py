"""Entidad de dominio User."""
from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    """Entidad que representa un usuario en el sistema."""
    id: Optional[int]
    username: str
    email: str
    hashed_password: str
    is_active: bool = True
