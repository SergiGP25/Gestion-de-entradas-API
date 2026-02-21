"""Caso de uso - Registro - Single Responsibility."""
from dataclasses import dataclass

from app.domain.entities.registro import Registro
from app.domain.repositories.aspirante_repository import IAspiranteRepository
from app.domain.repositories.marca_repository import IMarcaRepository
from app.domain.repositories.registro_repository import IRegistroRepository
from app.domain.repositories.sucursal_repository import ISucursalRepository


@dataclass
class RegistroConDetalle:
    """Registro con nombres expandidos para la API."""

    id: int
    marca_id: int
    sucursal_id: int
    aspirante_id: int
    marca_nombre: str
    sucursal_nombre: str
    aspirante_nombre: str
    created_at: object
    updated_at: object | None


class RegistroUseCase:
    """Orquesta las operaciones de negocio para Registros."""

    def __init__(
        self,
        registro_repo: IRegistroRepository,
        marca_repo: IMarcaRepository,
        sucursal_repo: ISucursalRepository,
        aspirante_repo: IAspiranteRepository,
    ) -> None:
        self._registro_repo = registro_repo
        self._marca_repo = marca_repo
        self._sucursal_repo = sucursal_repo
        self._aspirante_repo = aspirante_repo

    def get_all(self) -> list[Registro]:
        """Obtiene todos los registros."""
        return self._registro_repo.get_all()

    def get_all_with_details(self) -> list[RegistroConDetalle]:
        """Obtiene todos los registros con nombres expandidos."""
        registros = self._registro_repo.get_all()
        result = []
        for r in registros:
            marca = self._marca_repo.get_by_id(r.marca_id)
            sucursal = self._sucursal_repo.get_by_id(r.sucursal_id)
            aspirante = self._aspirante_repo.get_by_id(r.aspirante_id)
            if marca and sucursal and aspirante:
                result.append(
                    RegistroConDetalle(
                        id=r.id or 0,
                        marca_id=r.marca_id,
                        sucursal_id=r.sucursal_id,
                        aspirante_id=r.aspirante_id,
                        marca_nombre=marca.nombre,
                        sucursal_nombre=sucursal.nombre,
                        aspirante_nombre=aspirante.nombre_completo,
                        created_at=r.created_at,
                        updated_at=r.updated_at,
                    )
                )
        return result

    def get_by_id(self, registro_id: int) -> Registro | None:
        """Obtiene un registro por ID."""
        return self._registro_repo.get_by_id(registro_id)

    def create(self, marca_id: int, sucursal_id: int, aspirante_id: int) -> Registro | None:
        """Crea un registro. Valida que existan marca, sucursal y aspirante."""
        if not self._marca_repo.get_by_id(marca_id):
            return None
        if not self._sucursal_repo.get_by_id(sucursal_id):
            return None
        if not self._aspirante_repo.get_by_id(aspirante_id):
            return None
        return self._registro_repo.create(
            Registro(
                id=None,
                marca_id=marca_id,
                sucursal_id=sucursal_id,
                aspirante_id=aspirante_id,
            )
        )

    def update(
        self,
        registro_id: int,
        marca_id: int,
        sucursal_id: int,
        aspirante_id: int,
    ) -> Registro | None:
        """Actualiza un registro. Valida referencias."""
        registro = self._registro_repo.get_by_id(registro_id)
        if not registro:
            return None
        if not self._marca_repo.get_by_id(marca_id):
            return None
        if not self._sucursal_repo.get_by_id(sucursal_id):
            return None
        if not self._aspirante_repo.get_by_id(aspirante_id):
            return None
        return self._registro_repo.update(
            Registro(
                id=registro_id,
                marca_id=marca_id,
                sucursal_id=sucursal_id,
                aspirante_id=aspirante_id,
            )
        )

    def delete(self, registro_id: int) -> bool:
        """Elimina un registro."""
        return self._registro_repo.delete(registro_id)
