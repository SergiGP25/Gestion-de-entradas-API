"""Tests de endpoints de Sucursales."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # src


def test_listar_sucursales_retorna_200(client, mock_sucursal_use_case) -> None:
    """GET /api/v1/sucursales retorna 200 y lista."""
    response = client.get("/api/v1/sucursales")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["nombre"] == "Chapinero"
    assert data[0]["id"] == 1
    mock_sucursal_use_case.get_all.assert_called_once()


def test_listar_sucursales_vacia(client, mock_sucursal_use_case) -> None:
    """GET /api/v1/sucursales retorna lista vacía."""
    mock_sucursal_use_case.get_all.return_value = []

    response = client.get("/api/v1/sucursales")

    assert response.status_code == 200
    assert response.json() == []


def test_obtener_sucursal_por_id(client, mock_sucursal_use_case) -> None:
    """GET /api/v1/sucursales/{id} retorna la sucursal."""
    response = client.get("/api/v1/sucursales/1")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["nombre"] == "Chapinero"
    mock_sucursal_use_case.get_by_id.assert_called_once_with(1)


def test_obtener_sucursal_no_encontrada(client, mock_sucursal_use_case) -> None:
    """GET /api/v1/sucursales/{id} retorna 404 cuando no existe."""
    mock_sucursal_use_case.get_by_id.return_value = None

    response = client.get("/api/v1/sucursales/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Sucursal no encontrada"


def test_crear_sucursal(client, mock_sucursal_use_case) -> None:
    """POST /api/v1/sucursales crea una nueva sucursal."""
    response = client.post("/api/v1/sucursales", json={"nombre": "Nueva Sucursal"})

    assert response.status_code == 201
    mock_sucursal_use_case.create.assert_called_once_with(nombre="Nueva Sucursal")


def test_actualizar_sucursal(client, mock_sucursal_use_case) -> None:
    """PUT /api/v1/sucursales/{id} actualiza la sucursal."""
    response = client.put("/api/v1/sucursales/1", json={"nombre": "Chapinero Updated"})

    assert response.status_code == 200
    mock_sucursal_use_case.update.assert_called_once_with(
        sucursal_id=1, nombre="Chapinero Updated"
    )


def test_actualizar_sucursal_no_encontrada(client, mock_sucursal_use_case) -> None:
    """PUT /api/v1/sucursales/{id} retorna 404 cuando no existe."""
    mock_sucursal_use_case.update.return_value = None

    response = client.put("/api/v1/sucursales/999", json={"nombre": "Nueva"})

    assert response.status_code == 404
    assert response.json()["detail"] == "Sucursal no encontrada"


def test_eliminar_sucursal(client, mock_sucursal_use_case) -> None:
    """DELETE /api/v1/sucursales/{id} elimina la sucursal."""
    response = client.delete("/api/v1/sucursales/1")

    assert response.status_code == 204
    mock_sucursal_use_case.delete.assert_called_once_with(1)


def test_eliminar_sucursal_no_encontrada(client, mock_sucursal_use_case) -> None:
    """DELETE /api/v1/sucursales/{id} retorna 404 cuando no existe."""
    mock_sucursal_use_case.delete.return_value = False

    response = client.delete("/api/v1/sucursales/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Sucursal no encontrada"
