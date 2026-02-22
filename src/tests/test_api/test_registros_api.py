"""Tests de endpoints de Registros."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # src

from app.application.use_cases.registro_use_case import RegistroConDetalle
from app.domain.entities.registro import Registro


def test_listar_registros_retorna_200(client, mock_registro_use_case) -> None:
    """GET /api/v1/registros retorna 200 y lista con detalles."""
    response = client.get("/api/v1/registros")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["marca_nombre"] == "Mazda"
    assert data[0]["sucursal_nombre"] == "Chapinero"
    assert data[0]["aspirante_nombre"] == "David Sandoval"
    mock_registro_use_case.get_all_with_details.assert_called_once()


def test_listar_registros_vacia(client, mock_registro_use_case) -> None:
    """GET /api/v1/registros retorna lista vacía."""
    mock_registro_use_case.get_all_with_details.return_value = []

    response = client.get("/api/v1/registros")

    assert response.status_code == 200
    assert response.json() == []


def test_obtener_registro_por_id(client, mock_registro_use_case) -> None:
    """GET /api/v1/registros/{id} retorna el registro con detalles."""
    detalle = RegistroConDetalle(
        id=1,
        marca_id=1,
        sucursal_id=1,
        aspirante_id=1,
        marca_nombre="Mazda",
        sucursal_nombre="Chapinero",
        aspirante_nombre="David Sandoval",
        created_at=None,
        updated_at=None,
    )
    mock_registro_use_case.get_by_id.return_value = Registro(
        id=1, marca_id=1, sucursal_id=1, aspirante_id=1, created_at=None, updated_at=None
    )
    mock_registro_use_case.get_all_with_details.return_value = [detalle]

    response = client.get("/api/v1/registros/1")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["marca_nombre"] == "Mazda"
    assert data["sucursal_nombre"] == "Chapinero"
    assert data["aspirante_nombre"] == "David Sandoval"


def test_obtener_registro_no_encontrado(client, mock_registro_use_case) -> None:
    """GET /api/v1/registros/{id} retorna 404 cuando no existe."""
    mock_registro_use_case.get_by_id.return_value = None

    response = client.get("/api/v1/registros/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Registro no encontrado"


def test_crear_registro(client, mock_registro_use_case) -> None:
    """POST /api/v1/registros crea un nuevo registro."""
    response = client.post(
        "/api/v1/registros",
        json={"marca_id": 1, "sucursal_id": 1, "aspirante_id": 1},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["marca_id"] == 1
    assert data["sucursal_id"] == 1
    assert data["aspirante_id"] == 1
    mock_registro_use_case.create.assert_called_once_with(
        marca_id=1, sucursal_id=1, aspirante_id=1
    )


def test_crear_registro_referencias_invalidas(client, mock_registro_use_case) -> None:
    """POST /api/v1/registros retorna 400 cuando IDs no existen."""
    mock_registro_use_case.create.return_value = None

    response = client.post(
        "/api/v1/registros",
        json={"marca_id": 999, "sucursal_id": 999, "aspirante_id": 999},
    )

    assert response.status_code == 400
    assert "no encontrado" in response.json()["detail"].lower()


def test_actualizar_registro(client, mock_registro_use_case) -> None:
    """PUT /api/v1/registros/{id} actualiza el registro."""
    response = client.put(
        "/api/v1/registros/1",
        json={"marca_id": 2, "sucursal_id": 2, "aspirante_id": 2},
    )

    assert response.status_code == 200
    mock_registro_use_case.update.assert_called_once_with(
        registro_id=1,
        marca_id=2,
        sucursal_id=2,
        aspirante_id=2,
    )


def test_actualizar_registro_no_encontrado(client, mock_registro_use_case) -> None:
    """PUT /api/v1/registros/{id} retorna 404 cuando no existe."""
    mock_registro_use_case.update.return_value = None

    response = client.put(
        "/api/v1/registros/999",
        json={"marca_id": 1, "sucursal_id": 1, "aspirante_id": 1},
    )

    assert response.status_code == 404
    assert "no encontrado" in response.json()["detail"].lower()


def test_eliminar_registro(client, mock_registro_use_case) -> None:
    """DELETE /api/v1/registros/{id} elimina el registro."""
    response = client.delete("/api/v1/registros/1")

    assert response.status_code == 204
    mock_registro_use_case.delete.assert_called_once_with(1)


def test_eliminar_registro_no_encontrado(client, mock_registro_use_case) -> None:
    """DELETE /api/v1/registros/{id} retorna 404 cuando no existe."""
    mock_registro_use_case.delete.return_value = False

    response = client.delete("/api/v1/registros/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Registro no encontrado"
