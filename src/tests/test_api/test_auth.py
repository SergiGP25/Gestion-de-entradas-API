"""Pruebas de integración para autenticación."""
import pytest
from fastapi import Depends
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.core.database import get_db
from app.infrastructure.database.models.base import Base

# Setup database para pruebas
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_auth.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="module", autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


client = TestClient(app)


def test_register_user():
    response = client.post(
        "/api/v1/auth/register",
        json={"username": "testuser", "email": "test@example.com", "password": "testpassword"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data


def test_register_duplicate_username():
    client.post(
        "/api/v1/auth/register",
        json={"username": "dupuser", "email": "dup1@example.com", "password": "testpassword"},
    )
    response = client.post(
        "/api/v1/auth/register",
        json={"username": "dupuser", "email": "dup2@example.com", "password": "testpassword"},
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "El nombre de usuario ya está registrado."


def test_login_success():
    # Registrar usuario primero
    client.post(
        "/api/v1/auth/register",
        json={"username": "loginuser", "email": "login@example.com", "password": "password123"},
    )
    
    # Login
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "loginuser", "password": "password123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password():
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "loginuser", "password": "wrongpassword"},
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Usuario o contraseña incorrectos"


def test_protected_route_unauthorized():
    # Intentar acceder a un endpoint sin token (si estuviera protegido)
    # Por ahora, vamos a proteger un endpoint para probar
    from app.api.v1.endpoints import sucursales
    from app.api.v1.deps import get_current_user
    
    # Protegemos temporalmente el endpoint de sucursales para el test
    original_dependency = app.dependency_overrides.get(get_current_user)
    
    @app.get("/api/v1/test-protected")
    def protected_test_route(current_user=Depends(get_current_user)):
        return {"status": "ok", "user": current_user.username}
    
    response = client.get("/api/v1/test-protected")
    assert response.status_code == 401
