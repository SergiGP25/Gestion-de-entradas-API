"""Endpoints para Marcas."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, get_marca_use_case
from app.api.v1.deps import get_current_user
from app.application.dtos.marca import MarcaCreate, MarcaResponse, MarcaUpdate
from app.application.use_cases.marca_use_case import MarcaUseCase

router = APIRouter(prefix="/marcas", tags=["Marcas"], dependencies=[Depends(get_current_user)])


def _get_use_case(db: Session = Depends(get_db)) -> MarcaUseCase:
    return get_marca_use_case(db)


@router.get("", response_model=list[MarcaResponse])
def listar_marcas(use_case: MarcaUseCase = Depends(_get_use_case)):
    """Lista todas las marcas."""
    marcas = use_case.get_all()
    return [MarcaResponse(id=m.id or 0, nombre=m.nombre, created_at=m.created_at) for m in marcas]


@router.get("/{marca_id}", response_model=MarcaResponse)
def obtener_marca(marca_id: int, use_case: MarcaUseCase = Depends(_get_use_case)):
    """Obtiene una marca por ID."""
    marca = use_case.get_by_id(marca_id)
    if not marca:
        raise HTTPException(status_code=404, detail="Marca no encontrada")
    return MarcaResponse(id=marca.id or 0, nombre=marca.nombre, created_at=marca.created_at)


@router.post("", response_model=MarcaResponse, status_code=201)
def crear_marca(dto: MarcaCreate, use_case: MarcaUseCase = Depends(_get_use_case)):
    """Crea una nueva marca."""
    marca = use_case.create(nombre=dto.nombre)
    return MarcaResponse(id=marca.id or 0, nombre=marca.nombre, created_at=marca.created_at)


@router.put("/{marca_id}", response_model=MarcaResponse)
def actualizar_marca(
    marca_id: int, dto: MarcaUpdate, use_case: MarcaUseCase = Depends(_get_use_case)
):
    """Actualiza una marca existente."""
    marca = use_case.update(marca_id=marca_id, nombre=dto.nombre)
    if not marca:
        raise HTTPException(status_code=404, detail="Marca no encontrada")
    return MarcaResponse(id=marca.id or 0, nombre=marca.nombre, created_at=marca.created_at)


@router.delete("/{marca_id}", status_code=204)
def eliminar_marca(marca_id: int, use_case: MarcaUseCase = Depends(_get_use_case)):
    """Elimina una marca."""
    if not use_case.delete(marca_id):
        raise HTTPException(status_code=404, detail="Marca no encontrada")
