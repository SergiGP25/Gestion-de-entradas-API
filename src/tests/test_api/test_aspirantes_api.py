"""Tests de endpoints de Aspirantes."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # src


def test_listar_aspirantes_retorna_200(client, mock_aspirante_use_case) -> None:
    """GET /api/v1/aspirantes retorna 200 y lista."""
    response = client.get("/api/v1/aspirantes")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["nombre_completo"] == "David Sandoval"
    assert data[0]["id"] == 1
    mock_aspirante_use_case.get_all.assert_called_once()


def test_listar_aspirantes_vacia(client, mock_aspirante_use_case) -> None:
    """GET /api/v1/aspirantes retorna lista vacía."""
    mock_aspirante_use_case.get_all.return_value = []

    response = client.get("/api/v1/aspirantes")

    assert response.status_code == 200
    assert response.json() == []


def test_obtener_aspirante_por_id(client, mock_aspirante_use_case) -> None:
    """GET /api/v1/aspirantes/{id} retorna el aspirante."""
    response = client.get("/api/v1/aspirantes/1")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["nombre_completo"] == "David Sandoval"
    mock_aspirante_use_case.get_by_id.assert_called_once_with(1)


def test_obtener_aspirante_no_encontrado(client, mock_aspirante_use_case) -> None:
    """GET /api/v1/aspirantes/{id} retorna 404 cuando no existe."""
    mock_aspirante_use_case.get_by_id.return_value = None

    response = client.get("/api/v1/aspirantes/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Aspirante no encontrado"


def test_crear_aspirante(client, mock_aspirante_use_case) -> None:
    """POST /api/v1/aspirantes crea un nuevo aspirante."""
    response = client.post(
        "/api/v1/aspirantes",
        json={"nombre_completo": "Juan Pérez"},
    )

    assert response.status_code == 201
    mock_aspirante_use_case.create.assert_called_once_with(nombre_completo="Juan Pérez")


def test_actualizar_aspirante(client, mock_aspirante_use_case) -> None:
    """PUT /api/v1/aspirantes/{id} actualiza el aspirante."""
    response = client.put(
        "/api/v1/aspirantes/1",
        json={"nombre_completo": "David Sandoval Updated"},
    )

    assert response.status_code == 200
    mock_aspirante_use_case.update.assert_called_once_with(
        aspirante_id=1, nombre_completo="David Sandoval Updated"
    )


def test_actualizar_aspirante_no_encontrado(client, mock_aspirante_use_case) -> None:
    """PUT /api/v1/aspirantes/{id} retorna 404 cuando no existe."""
    mock_aspirante_use_case.update.return_value = None

    response = client.put(
        "/api/v1/aspirantes/999",
        json={"nombre_completo": "Nuevo"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Aspirante no encontrado"


def test_eliminar_aspirante(client, mock_aspirante_use_case) -> None:
    """DELETE /api/v1/aspirantes/{id} elimina el aspirante."""
    response = client.delete("/api/v1/aspirantes/1")

    assert response.status_code == 204
    mock_aspirante_use_case.delete.assert_called_once_with(1)


def test_eliminar_aspirante_no_encontrado(client, mock_aspirante_use_case) -> None:
    """DELETE /api/v1/aspirantes/{id} retorna 404 cuando no existe."""
    mock_aspirante_use_case.delete.return_value = False

    response = client.delete("/api/v1/aspirantes/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Aspirante no encontrado"
