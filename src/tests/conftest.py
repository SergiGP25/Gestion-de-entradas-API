"""Fixtures compartidas para pruebas - Mocks y TestClient."""
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient

# Añadir src al path (conftest está en src/tests/)
src_path = Path(__file__).parent.parent
sys.path.insert(0, str(src_path))

from app.api.dependencies import get_db
from app.application.use_cases.aspirante_use_case import AspiranteUseCase
from app.application.use_cases.marca_use_case import MarcaUseCase
from app.application.use_cases.registro_use_case import RegistroConDetalle, RegistroUseCase
from app.application.use_cases.sucursal_use_case import SucursalUseCase
from app.domain.entities.aspirante import Aspirante
from app.domain.entities.marca import Marca
from app.domain.entities.registro import Registro
from app.domain.entities.sucursal import Sucursal
from app.main import app


# --- Factories de entidades mock ---


@pytest.fixture
def mock_marca() -> Marca:
    """Entidad Marca mock."""
    return Marca(id=1, nombre="Mazda", created_at=None)


@pytest.fixture
def mock_sucursal() -> Sucursal:
    """Entidad Sucursal mock."""
    return Sucursal(id=1, nombre="Chapinero", created_at=None)


@pytest.fixture
def mock_aspirante() -> Aspirante:
    """Entidad Aspirante mock."""
    return Aspirante(id=1, nombre_completo="David Sandoval", created_at=None)


@pytest.fixture
def mock_registro() -> Registro:
    """Entidad Registro mock."""
    return Registro(
        id=1,
        marca_id=1,
        sucursal_id=1,
        aspirante_id=1,
        created_at=None,
        updated_at=None,
    )


@pytest.fixture
def mock_registro_con_detalle() -> RegistroConDetalle:
    """RegistroConDetalle mock."""
    return RegistroConDetalle(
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


# --- Use cases mock ---


@pytest.fixture
def mock_marca_use_case(mock_marca: Marca) -> MagicMock:
    """MarcaUseCase mock configurado."""
    use_case = MagicMock(spec=MarcaUseCase)
    use_case.get_all.return_value = [mock_marca]
    use_case.get_by_id.return_value = mock_marca
    use_case.create.return_value = mock_marca
    use_case.update.return_value = mock_marca
    use_case.delete.return_value = True
    return use_case


@pytest.fixture
def mock_sucursal_use_case(mock_sucursal: Sucursal) -> MagicMock:
    """SucursalUseCase mock configurado."""
    use_case = MagicMock(spec=SucursalUseCase)
    use_case.get_all.return_value = [mock_sucursal]
    use_case.get_by_id.return_value = mock_sucursal
    use_case.create.return_value = mock_sucursal
    use_case.update.return_value = mock_sucursal
    use_case.delete.return_value = True
    return use_case


@pytest.fixture
def mock_aspirante_use_case(mock_aspirante: Aspirante) -> MagicMock:
    """AspiranteUseCase mock configurado."""
    use_case = MagicMock(spec=AspiranteUseCase)
    use_case.get_all.return_value = [mock_aspirante]
    use_case.get_by_id.return_value = mock_aspirante
    use_case.create.return_value = mock_aspirante
    use_case.update.return_value = mock_aspirante
    use_case.delete.return_value = True
    return use_case


@pytest.fixture
def mock_registro_use_case(
    mock_registro: Registro,
    mock_registro_con_detalle: RegistroConDetalle,
) -> MagicMock:
    """RegistroUseCase mock configurado."""
    use_case = MagicMock(spec=RegistroUseCase)
    use_case.get_all.return_value = [mock_registro]
    use_case.get_all_with_details.return_value = [mock_registro_con_detalle]
    use_case.get_by_id.return_value = mock_registro
    use_case.create.return_value = mock_registro
    use_case.update.return_value = mock_registro
    use_case.delete.return_value = True
    return use_case


# --- TestClient con overrides ---


@pytest.fixture
def client(
    mock_marca_use_case: MagicMock,
    mock_sucursal_use_case: MagicMock,
    mock_aspirante_use_case: MagicMock,
    mock_registro_use_case: MagicMock,
) -> TestClient:
    """TestClient con dependencias mockeadas."""
    # Mock de get_db (no usar BD real)
    def mock_get_db():
        yield MagicMock()

    app.dependency_overrides[get_db] = mock_get_db

    # Parchear factories de use cases en cada módulo de endpoints
    with patch(
        "app.api.v1.endpoints.marcas.get_marca_use_case",
        return_value=mock_marca_use_case,
    ), patch(
        "app.api.v1.endpoints.sucursales.get_sucursal_use_case",
        return_value=mock_sucursal_use_case,
    ), patch(
        "app.api.v1.endpoints.aspirantes.get_aspirante_use_case",
        return_value=mock_aspirante_use_case,
    ), patch(
        "app.api.v1.endpoints.registros.get_registro_use_case",
        return_value=mock_registro_use_case,
    ):
        with TestClient(app) as test_client:
            yield test_client

    app.dependency_overrides.clear()
