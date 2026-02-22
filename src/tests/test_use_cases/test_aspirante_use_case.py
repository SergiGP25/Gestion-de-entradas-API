"""Tests unitarios para AspiranteUseCase."""
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # src

from app.application.use_cases.aspirante_use_case import AspiranteUseCase
from app.domain.entities.aspirante import Aspirante


@pytest.fixture
def mock_repository() -> MagicMock:
    """Repositorio Aspirante mock."""
    return MagicMock()


@pytest.fixture
def aspirante_use_case(mock_repository: MagicMock) -> AspiranteUseCase:
    """AspiranteUseCase con repositorio mockeado."""
    return AspiranteUseCase(mock_repository)


def test_get_all_retorna_lista(
    aspirante_use_case: AspiranteUseCase, mock_repository: MagicMock
) -> None:
    """get_all delega al repositorio."""
    aspirantes = [Aspirante(id=1, nombre_completo="David Sandoval", created_at=None)]
    mock_repository.get_all.return_value = aspirantes

    resultado = aspirante_use_case.get_all()

    assert resultado == aspirantes
    mock_repository.get_all.assert_called_once()


def test_get_by_id_retorna_aspirante(
    aspirante_use_case: AspiranteUseCase, mock_repository: MagicMock
) -> None:
    """get_by_id retorna aspirante cuando existe."""
    aspirante = Aspirante(id=1, nombre_completo="David Sandoval", created_at=None)
    mock_repository.get_by_id.return_value = aspirante

    assert aspirante_use_case.get_by_id(1) == aspirante


def test_get_by_id_retorna_none(
    aspirante_use_case: AspiranteUseCase, mock_repository: MagicMock
) -> None:
    """get_by_id retorna None cuando no existe."""
    mock_repository.get_by_id.return_value = None
    assert aspirante_use_case.get_by_id(999) is None


def test_create_aspirante(
    aspirante_use_case: AspiranteUseCase, mock_repository: MagicMock
) -> None:
    """create crea nuevo aspirante."""
    creado = Aspirante(id=1, nombre_completo="David Sandoval", created_at=None)
    mock_repository.create.return_value = creado

    resultado = aspirante_use_case.create("David Sandoval")

    assert resultado.nombre_completo == "David Sandoval"
    mock_repository.create.assert_called_once()
    call_args = mock_repository.create.call_args[0][0]
    assert call_args.nombre_completo == "David Sandoval"


def test_update_aspirante_existente(
    aspirante_use_case: AspiranteUseCase, mock_repository: MagicMock
) -> None:
    """update actualiza aspirante existente."""
    mock_repository.get_by_id.return_value = Aspirante(id=1, nombre_completo="Viejo", created_at=None)
    actualizado = Aspirante(id=1, nombre_completo="David Sandoval", created_at=None)
    mock_repository.update.return_value = actualizado

    resultado = aspirante_use_case.update(1, "David Sandoval")

    assert resultado.nombre_completo == "David Sandoval"
    mock_repository.update.assert_called_once()


def test_update_retorna_none(
    aspirante_use_case: AspiranteUseCase, mock_repository: MagicMock
) -> None:
    """update retorna None cuando no existe."""
    mock_repository.get_by_id.return_value = None
    assert aspirante_use_case.update(999, "Nuevo") is None


def test_delete_elimina(
    aspirante_use_case: AspiranteUseCase, mock_repository: MagicMock
) -> None:
    """delete elimina y retorna True."""
    mock_repository.delete.return_value = True
    assert aspirante_use_case.delete(1) is True
    mock_repository.delete.assert_called_once_with(1)
