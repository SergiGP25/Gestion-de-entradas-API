"""Tests unitarios para SucursalUseCase."""
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # src

from app.application.use_cases.sucursal_use_case import SucursalUseCase
from app.domain.entities.sucursal import Sucursal


@pytest.fixture
def mock_repository() -> MagicMock:
    """Repositorio Sucursal mock."""
    return MagicMock()


@pytest.fixture
def sucursal_use_case(mock_repository: MagicMock) -> SucursalUseCase:
    """SucursalUseCase con repositorio mockeado."""
    return SucursalUseCase(mock_repository)


def test_get_all_retorna_lista(
    sucursal_use_case: SucursalUseCase, mock_repository: MagicMock
) -> None:
    """get_all delega al repositorio."""
    sucursales = [Sucursal(id=1, nombre="Chapinero", created_at=None)]
    mock_repository.get_all.return_value = sucursales

    resultado = sucursal_use_case.get_all()

    assert resultado == sucursales
    mock_repository.get_all.assert_called_once()


def test_get_by_id_retorna_sucursal(
    sucursal_use_case: SucursalUseCase, mock_repository: MagicMock
) -> None:
    """get_by_id retorna sucursal cuando existe."""
    sucursal = Sucursal(id=1, nombre="Chapinero", created_at=None)
    mock_repository.get_by_id.return_value = sucursal

    assert sucursal_use_case.get_by_id(1) == sucursal
    mock_repository.get_by_id.assert_called_once_with(1)


def test_get_by_id_retorna_none(
    sucursal_use_case: SucursalUseCase, mock_repository: MagicMock
) -> None:
    """get_by_id retorna None cuando no existe."""
    mock_repository.get_by_id.return_value = None
    assert sucursal_use_case.get_by_id(999) is None


def test_create_nueva_sucursal(
    sucursal_use_case: SucursalUseCase, mock_repository: MagicMock
) -> None:
    """create crea sucursal nueva cuando no existe."""
    mock_repository.get_by_nombre.return_value = None
    sucursal_creada = Sucursal(id=1, nombre="Chapinero", created_at=None)
    mock_repository.create.return_value = sucursal_creada

    resultado = sucursal_use_case.create("Chapinero")

    assert resultado.nombre == "Chapinero"
    mock_repository.create.assert_called_once()


def test_create_reutiliza_existente(
    sucursal_use_case: SucursalUseCase, mock_repository: MagicMock
) -> None:
    """create retorna existente si nombre ya existe."""
    existente = Sucursal(id=1, nombre="Chapinero", created_at=None)
    mock_repository.get_by_nombre.return_value = existente

    resultado = sucursal_use_case.create("Chapinero")

    assert resultado == existente
    mock_repository.create.assert_not_called()


def test_update_sucursal_existente(
    sucursal_use_case: SucursalUseCase, mock_repository: MagicMock
) -> None:
    """update actualiza sucursal existente."""
    mock_repository.get_by_id.return_value = Sucursal(id=1, nombre="Viejo", created_at=None)
    actualizada = Sucursal(id=1, nombre="Chapinero Nuevo", created_at=None)
    mock_repository.update.return_value = actualizada

    resultado = sucursal_use_case.update(1, "Chapinero Nuevo")

    assert resultado.nombre == "Chapinero Nuevo"
    mock_repository.update.assert_called_once()


def test_update_retorna_none(
    sucursal_use_case: SucursalUseCase, mock_repository: MagicMock
) -> None:
    """update retorna None cuando no existe."""
    mock_repository.get_by_id.return_value = None
    assert sucursal_use_case.update(999, "Nueva") is None


def test_delete_elimina(
    sucursal_use_case: SucursalUseCase, mock_repository: MagicMock
) -> None:
    """delete elimina y retorna True."""
    mock_repository.delete.return_value = True
    assert sucursal_use_case.delete(1) is True
    mock_repository.delete.assert_called_once_with(1)
