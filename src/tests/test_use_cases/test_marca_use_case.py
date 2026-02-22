"""Tests unitarios para MarcaUseCase."""
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # src

from app.application.use_cases.marca_use_case import MarcaUseCase
from app.domain.entities.marca import Marca


@pytest.fixture
def mock_repository() -> MagicMock:
    """Repositorio Marca mock."""
    return MagicMock()


@pytest.fixture
def marca_use_case(mock_repository: MagicMock) -> MarcaUseCase:
    """MarcaUseCase con repositorio mockeado."""
    return MarcaUseCase(mock_repository)


def test_get_all_retorna_lista_de_marcas(
    marca_use_case: MarcaUseCase, mock_repository: MagicMock
) -> None:
    """get_all delega al repositorio y retorna la lista."""
    marcas_esperadas = [
        Marca(id=1, nombre="Mazda", created_at=None),
        Marca(id=2, nombre="Ford", created_at=None),
    ]
    mock_repository.get_all.return_value = marcas_esperadas

    resultado = marca_use_case.get_all()

    assert resultado == marcas_esperadas
    mock_repository.get_all.assert_called_once()


def test_get_by_id_retorna_marca_existente(
    marca_use_case: MarcaUseCase, mock_repository: MagicMock
) -> None:
    """get_by_id retorna la marca cuando existe."""
    marca = Marca(id=1, nombre="Mazda", created_at=None)
    mock_repository.get_by_id.return_value = marca

    resultado = marca_use_case.get_by_id(1)

    assert resultado == marca
    mock_repository.get_by_id.assert_called_once_with(1)


def test_get_by_id_retorna_none_cuando_no_existe(
    marca_use_case: MarcaUseCase, mock_repository: MagicMock
) -> None:
    """get_by_id retorna None cuando no existe."""
    mock_repository.get_by_id.return_value = None

    resultado = marca_use_case.get_by_id(999)

    assert resultado is None


def test_create_nueva_marca(
    marca_use_case: MarcaUseCase, mock_repository: MagicMock
) -> None:
    """create crea una marca nueva cuando no existe."""
    mock_repository.get_by_nombre.return_value = None
    marca_creada = Marca(id=1, nombre="Mazda", created_at=None)
    mock_repository.create.return_value = marca_creada

    resultado = marca_use_case.create("Mazda")

    assert resultado.nombre == "Mazda"
    mock_repository.get_by_nombre.assert_called_once_with("Mazda")
    mock_repository.create.assert_called_once()
    call_args = mock_repository.create.call_args[0][0]
    assert call_args.nombre == "Mazda"
    assert call_args.id is None


def test_create_reutiliza_marca_existente(
    marca_use_case: MarcaUseCase, mock_repository: MagicMock
) -> None:
    """create retorna la marca existente si el nombre ya existe."""
    marca_existente = Marca(id=1, nombre="Mazda", created_at=None)
    mock_repository.get_by_nombre.return_value = marca_existente

    resultado = marca_use_case.create("Mazda")

    assert resultado == marca_existente
    mock_repository.get_by_nombre.assert_called_once_with("Mazda")
    mock_repository.create.assert_not_called()


def test_update_marca_existente(
    marca_use_case: MarcaUseCase, mock_repository: MagicMock
) -> None:
    """update actualiza una marca existente."""
    marca_actualizada = Marca(id=1, nombre="Mazda Updated", created_at=None)
    mock_repository.get_by_id.return_value = Marca(id=1, nombre="Mazda", created_at=None)
    mock_repository.update.return_value = marca_actualizada

    resultado = marca_use_case.update(1, "Mazda Updated")

    assert resultado.nombre == "Mazda Updated"
    mock_repository.get_by_id.assert_called_once_with(1)
    mock_repository.update.assert_called_once()
    call_args = mock_repository.update.call_args[0][0]
    assert call_args.id == 1
    assert call_args.nombre == "Mazda Updated"


def test_update_retorna_none_cuando_no_existe(
    marca_use_case: MarcaUseCase, mock_repository: MagicMock
) -> None:
    """update retorna None cuando la marca no existe."""
    mock_repository.get_by_id.return_value = None

    resultado = marca_use_case.update(999, "Nueva")

    assert resultado is None
    mock_repository.update.assert_not_called()


def test_delete_elimina_marca(
    marca_use_case: MarcaUseCase, mock_repository: MagicMock
) -> None:
    """delete elimina la marca y retorna True."""
    mock_repository.delete.return_value = True

    resultado = marca_use_case.delete(1)

    assert resultado is True
    mock_repository.delete.assert_called_once_with(1)


def test_delete_retorna_false_cuando_no_existe(
    marca_use_case: MarcaUseCase, mock_repository: MagicMock
) -> None:
    """delete retorna False cuando la marca no existe."""
    mock_repository.delete.return_value = False

    resultado = marca_use_case.delete(999)

    assert resultado is False
