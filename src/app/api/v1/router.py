"""Router principal de la API v1."""
from fastapi import APIRouter

from app.api.v1.endpoints import aspirantes, auth, marcas, registros, sucursales

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(marcas.router)
api_router.include_router(sucursales.router)
api_router.include_router(aspirantes.router)
api_router.include_router(registros.router)
