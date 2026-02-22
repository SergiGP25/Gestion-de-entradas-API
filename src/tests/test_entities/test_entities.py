"""Tests de entidades de dominio."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # src

from app.domain.entities.aspirante import Aspirante
from app.domain.entities.marca import Marca
from app.domain.entities.registro import Registro
from app.domain.entities.sucursal import Sucursal


def test_marca_creacion() -> None:
    """Marca se crea con datos correctos."""
    marca = Marca(id=1, nombre="Mazda", created_at=None)
    assert marca.id == 1
    assert marca.nombre == "Mazda"
    assert marca.created_at is None


def test_sucursal_creacion() -> None:
    """Sucursal se crea con datos correctos."""
    sucursal = Sucursal(id=1, nombre="Chapinero", created_at=None)
    assert sucursal.id == 1
    assert sucursal.nombre == "Chapinero"


def test_aspirante_creacion() -> None:
    """Aspirante se crea con datos correctos."""
    aspirante = Aspirante(id=1, nombre_completo="David Sandoval", created_at=None)
    assert aspirante.id == 1
    assert aspirante.nombre_completo == "David Sandoval"


def test_registro_creacion() -> None:
    """Registro se crea con referencias correctas."""
    registro = Registro(
        id=1,
        marca_id=1,
        sucursal_id=1,
        aspirante_id=1,
        created_at=None,
        updated_at=None,
    )
    assert registro.id == 1
    assert registro.marca_id == 1
    assert registro.sucursal_id == 1
    assert registro.aspirante_id == 1
