"""Tests de endpoints de Marcas."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # src


def test_listar_marcas_retorna_200(client, mock_marca_use_case) -> None:
    """GET /api/v1/marcas retorna 200 y lista de marcas."""
    response = client.get("/api/v1/marcas")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["nombre"] == "Mazda"
    assert data[0]["id"] == 1
    mock_marca_use_case.get_all.assert_called_once()


def test_listar_marcas_vacia(client, mock_marca_use_case) -> None:
    """GET /api/v1/marcas retorna lista vacía cuando no hay marcas."""
    mock_marca_use_case.get_all.return_value = []

    response = client.get("/api/v1/marcas")

    assert response.status_code == 200
    assert response.json() == []


def test_obtener_marca_por_id(client, mock_marca_use_case) -> None:
    """GET /api/v1/marcas/{id} retorna la marca."""
    response = client.get("/api/v1/marcas/1")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["nombre"] == "Mazda"
    mock_marca_use_case.get_by_id.assert_called_once_with(1)


def test_obtener_marca_no_encontrada(client, mock_marca_use_case) -> None:
    """GET /api/v1/marcas/{id} retorna 404 cuando no existe."""
    mock_marca_use_case.get_by_id.return_value = None

    response = client.get("/api/v1/marcas/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Marca no encontrada"


def test_crear_marca(client, mock_marca_use_case) -> None:
    """POST /api/v1/marcas crea una nueva marca."""
    response = client.post("/api/v1/marcas", json={"nombre": "Ford"})

    assert response.status_code == 201
    data = response.json()
    assert data["nombre"] == "Mazda"  # Mock retorna Mazda
    mock_marca_use_case.create.assert_called_once_with(nombre="Ford")


def test_actualizar_marca(client, mock_marca_use_case) -> None:
    """PUT /api/v1/marcas/{id} actualiza la marca."""
    response = client.put("/api/v1/marcas/1", json={"nombre": "Mazda Updated"})

    assert response.status_code == 200
    mock_marca_use_case.update.assert_called_once_with(marca_id=1, nombre="Mazda Updated")


def test_actualizar_marca_no_encontrada(client, mock_marca_use_case) -> None:
    """PUT /api/v1/marcas/{id} retorna 404 cuando no existe."""
    mock_marca_use_case.update.return_value = None

    response = client.put("/api/v1/marcas/999", json={"nombre": "Nueva"})

    assert response.status_code == 404
    assert response.json()["detail"] == "Marca no encontrada"


def test_eliminar_marca(client, mock_marca_use_case) -> None:
    """DELETE /api/v1/marcas/{id} elimina la marca."""
    response = client.delete("/api/v1/marcas/1")

    assert response.status_code == 204
    mock_marca_use_case.delete.assert_called_once_with(1)


def test_eliminar_marca_no_encontrada(client, mock_marca_use_case) -> None:
    """DELETE /api/v1/marcas/{id} retorna 404 cuando no existe."""
    mock_marca_use_case.delete.return_value = False

    response = client.delete("/api/v1/marcas/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Marca no encontrada"
