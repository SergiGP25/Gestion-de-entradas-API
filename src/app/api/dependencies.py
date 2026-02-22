"""Inyección de dependencias - Dependency Inversion Principle."""
from collections.abc import Generator

from sqlalchemy.orm import Session

from app.application.use_cases.aspirante_use_case import AspiranteUseCase
from app.application.use_cases.marca_use_case import MarcaUseCase
from app.application.use_cases.registro_use_case import RegistroUseCase
from app.application.use_cases.sucursal_use_case import SucursalUseCase
from app.core.database import get_db
from app.infrastructure.database.repositories.aspirante_repository_impl import (
    AspiranteRepository,
)
from app.infrastructure.database.repositories.marca_repository_impl import MarcaRepository
from app.infrastructure.database.repositories.registro_repository_impl import (
    RegistroRepository,
)
from app.infrastructure.database.repositories.sucursal_repository_impl import (
    SucursalRepository,
)


def get_marca_use_case(db: Session) -> MarcaUseCase:
    """Factory para MarcaUseCase."""
    return MarcaUseCase(MarcaRepository(db))


def get_sucursal_use_case(db: Session) -> SucursalUseCase:
    """Factory para SucursalUseCase."""
    return SucursalUseCase(SucursalRepository(db))


def get_aspirante_use_case(db: Session) -> AspiranteUseCase:
    """Factory para AspiranteUseCase."""
    return AspiranteUseCase(AspiranteRepository(db))


def get_registro_use_case(db: Session) -> RegistroUseCase:
    """Factory para RegistroUseCase."""
    return RegistroUseCase(
        registro_repo=RegistroRepository(db),
        marca_repo=MarcaRepository(db),
        sucursal_repo=SucursalRepository(db),
        aspirante_repo=AspiranteRepository(db),
    )
