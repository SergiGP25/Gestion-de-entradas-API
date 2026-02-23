"""Endpoints para Sucursales."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, get_sucursal_use_case
from app.api.v1.deps import get_current_user
from app.application.dtos.sucursal import SucursalCreate, SucursalResponse, SucursalUpdate
from app.application.use_cases.sucursal_use_case import SucursalUseCase

router = APIRouter(prefix="/sucursales", tags=["Sucursales"], dependencies=[Depends(get_current_user)])


def _get_use_case(db: Session = Depends(get_db)) -> SucursalUseCase:
    return get_sucursal_use_case(db)


@router.get("", response_model=list[SucursalResponse])
def listar_sucursales(use_case: SucursalUseCase = Depends(_get_use_case)):
    """Lista todas las sucursales."""
    sucursales = use_case.get_all()
    return [
        SucursalResponse(id=s.id or 0, nombre=s.nombre, created_at=s.created_at)
        for s in sucursales
    ]


@router.get("/{sucursal_id}", response_model=SucursalResponse)
def obtener_sucursal(sucursal_id: int, use_case: SucursalUseCase = Depends(_get_use_case)):
    """Obtiene una sucursal por ID."""
    sucursal = use_case.get_by_id(sucursal_id)
    if not sucursal:
        raise HTTPException(status_code=404, detail="Sucursal no encontrada")
    return SucursalResponse(
        id=sucursal.id or 0, nombre=sucursal.nombre, created_at=sucursal.created_at
    )


@router.post("", response_model=SucursalResponse, status_code=201)
def crear_sucursal(dto: SucursalCreate, use_case: SucursalUseCase = Depends(_get_use_case)):
    """Crea una nueva sucursal."""
    sucursal = use_case.create(nombre=dto.nombre)
    return SucursalResponse(
        id=sucursal.id or 0, nombre=sucursal.nombre, created_at=sucursal.created_at
    )


@router.put("/{sucursal_id}", response_model=SucursalResponse)
def actualizar_sucursal(
    sucursal_id: int, dto: SucursalUpdate, use_case: SucursalUseCase = Depends(_get_use_case)
):
    """Actualiza una sucursal existente."""
    sucursal = use_case.update(sucursal_id=sucursal_id, nombre=dto.nombre)
    if not sucursal:
        raise HTTPException(status_code=404, detail="Sucursal no encontrada")
    return SucursalResponse(
        id=sucursal.id or 0, nombre=sucursal.nombre, created_at=sucursal.created_at
    )


@router.delete("/{sucursal_id}", status_code=204)
def eliminar_sucursal(sucursal_id: int, use_case: SucursalUseCase = Depends(_get_use_case)):
    """Elimina una sucursal."""
    if not use_case.delete(sucursal_id):
        raise HTTPException(status_code=404, detail="Sucursal no encontrada")
