"""Tests unitarios para RegistroUseCase."""
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # src

from app.application.use_cases.registro_use_case import RegistroConDetalle, RegistroUseCase
from app.domain.entities.aspirante import Aspirante
from app.domain.entities.marca import Marca
from app.domain.entities.registro import Registro
from app.domain.entities.sucursal import Sucursal


@pytest.fixture
def mock_registro_repo() -> MagicMock:
    """Repositorio Registro mock."""
    return MagicMock()


@pytest.fixture
def mock_marca_repo() -> MagicMock:
    """Repositorio Marca mock."""
    return MagicMock()


@pytest.fixture
def mock_sucursal_repo() -> MagicMock:
    """Repositorio Sucursal mock."""
    return MagicMock()


@pytest.fixture
def mock_aspirante_repo() -> MagicMock:
    """Repositorio Aspirante mock."""
    return MagicMock()


@pytest.fixture
def registro_use_case(
    mock_registro_repo: MagicMock,
    mock_marca_repo: MagicMock,
    mock_sucursal_repo: MagicMock,
    mock_aspirante_repo: MagicMock,
) -> RegistroUseCase:
    """RegistroUseCase con repositorios mockeados."""
    return RegistroUseCase(
        registro_repo=mock_registro_repo,
        marca_repo=mock_marca_repo,
        sucursal_repo=mock_sucursal_repo,
        aspirante_repo=mock_aspirante_repo,
    )


def test_get_all_retorna_registros(
    registro_use_case: RegistroUseCase, mock_registro_repo: MagicMock
) -> None:
    """get_all delega al repositorio de registros."""
    registros = [
        Registro(id=1, marca_id=1, sucursal_id=1, aspirante_id=1, created_at=None, updated_at=None)
    ]
    mock_registro_repo.get_all.return_value = registros

    resultado = registro_use_case.get_all()

    assert resultado == registros
    mock_registro_repo.get_all.assert_called_once()


def test_get_all_with_details_expande_nombres(
    registro_use_case: RegistroUseCase,
    mock_registro_repo: MagicMock,
    mock_marca_repo: MagicMock,
    mock_sucursal_repo: MagicMock,
    mock_aspirante_repo: MagicMock,
) -> None:
    """get_all_with_details retorna registros con nombres expandidos."""
    registro = Registro(id=1, marca_id=1, sucursal_id=1, aspirante_id=1, created_at=None, updated_at=None)
    mock_registro_repo.get_all.return_value = [registro]
    mock_marca_repo.get_by_id.return_value = Marca(id=1, nombre="Mazda", created_at=None)
    mock_sucursal_repo.get_by_id.return_value = Sucursal(id=1, nombre="Chapinero", created_at=None)
    mock_aspirante_repo.get_by_id.return_value = Aspirante(
        id=1, nombre_completo="David Sandoval", created_at=None
    )

    resultado = registro_use_case.get_all_with_details()

    assert len(resultado) == 1
    assert isinstance(resultado[0], RegistroConDetalle)
    assert resultado[0].marca_nombre == "Mazda"
    assert resultado[0].sucursal_nombre == "Chapinero"
    assert resultado[0].aspirante_nombre == "David Sandoval"


def test_get_all_with_details_omite_registros_con_referencias_invalidas(
    registro_use_case: RegistroUseCase,
    mock_registro_repo: MagicMock,
    mock_marca_repo: MagicMock,
    mock_sucursal_repo: MagicMock,
    mock_aspirante_repo: MagicMock,
) -> None:
    """get_all_with_details no incluye registros con marca/sucursal/aspirante inexistente."""
    registro = Registro(id=1, marca_id=1, sucursal_id=1, aspirante_id=1, created_at=None, updated_at=None)
    mock_registro_repo.get_all.return_value = [registro]
    mock_marca_repo.get_by_id.return_value = None  # Marca no existe

    resultado = registro_use_case.get_all_with_details()

    assert len(resultado) == 0


def test_create_valida_referencias(
    registro_use_case: RegistroUseCase,
    mock_registro_repo: MagicMock,
    mock_marca_repo: MagicMock,
    mock_sucursal_repo: MagicMock,
    mock_aspirante_repo: MagicMock,
) -> None:
    """create retorna None si marca no existe."""
    mock_marca_repo.get_by_id.return_value = None

    resultado = registro_use_case.create(1, 1, 1)

    assert resultado is None
    mock_registro_repo.create.assert_not_called()


def test_create_valida_sucursal(
    registro_use_case: RegistroUseCase,
    mock_registro_repo: MagicMock,
    mock_marca_repo: MagicMock,
    mock_sucursal_repo: MagicMock,
    mock_aspirante_repo: MagicMock,
) -> None:
    """create retorna None si sucursal no existe."""
    mock_marca_repo.get_by_id.return_value = Marca(id=1, nombre="Mazda", created_at=None)
    mock_sucursal_repo.get_by_id.return_value = None

    resultado = registro_use_case.create(1, 1, 1)

    assert resultado is None
    mock_registro_repo.create.assert_not_called()


def test_create_valida_aspirante(
    registro_use_case: RegistroUseCase,
    mock_registro_repo: MagicMock,
    mock_marca_repo: MagicMock,
    mock_sucursal_repo: MagicMock,
    mock_aspirante_repo: MagicMock,
) -> None:
    """create retorna None si aspirante no existe."""
    mock_marca_repo.get_by_id.return_value = Marca(id=1, nombre="Mazda", created_at=None)
    mock_sucursal_repo.get_by_id.return_value = Sucursal(id=1, nombre="Chapinero", created_at=None)
    mock_aspirante_repo.get_by_id.return_value = None

    resultado = registro_use_case.create(1, 1, 1)

    assert resultado is None
    mock_registro_repo.create.assert_not_called()


def test_create_exitoso(
    registro_use_case: RegistroUseCase,
    mock_registro_repo: MagicMock,
    mock_marca_repo: MagicMock,
    mock_sucursal_repo: MagicMock,
    mock_aspirante_repo: MagicMock,
) -> None:
    """create crea registro cuando todas las referencias son válidas."""
    registro_creado = Registro(
        id=1, marca_id=1, sucursal_id=1, aspirante_id=1, created_at=None, updated_at=None
    )
    mock_marca_repo.get_by_id.return_value = Marca(id=1, nombre="Mazda", created_at=None)
    mock_sucursal_repo.get_by_id.return_value = Sucursal(id=1, nombre="Chapinero", created_at=None)
    mock_aspirante_repo.get_by_id.return_value = Aspirante(
        id=1, nombre_completo="David Sandoval", created_at=None
    )
    mock_registro_repo.create.return_value = registro_creado

    resultado = registro_use_case.create(1, 1, 1)

    assert resultado == registro_creado
    mock_registro_repo.create.assert_called_once()
    call_args = mock_registro_repo.create.call_args[0][0]
    assert call_args.marca_id == 1
    assert call_args.sucursal_id == 1
    assert call_args.aspirante_id == 1


def test_update_retorna_none_si_registro_no_existe(
    registro_use_case: RegistroUseCase, mock_registro_repo: MagicMock
) -> None:
    """update retorna None si el registro no existe."""
    mock_registro_repo.get_by_id.return_value = None

    resultado = registro_use_case.update(999, 1, 1, 1)

    assert resultado is None
    mock_registro_repo.update.assert_not_called()


def test_delete_elimina(
    registro_use_case: RegistroUseCase, mock_registro_repo: MagicMock
) -> None:
    """delete delega al repositorio."""
    mock_registro_repo.delete.return_value = True

    resultado = registro_use_case.delete(1)

    assert resultado is True
    mock_registro_repo.delete.assert_called_once_with(1)
