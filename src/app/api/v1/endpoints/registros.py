"""Endpoints para Registros."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, get_registro_use_case
from app.api.v1.deps import get_current_user
from app.application.dtos.registro import (
    RegistroCreate,
    RegistroDetailResponse,
    RegistroResponse,
    RegistroUpdate,
)
from app.application.use_cases.registro_use_case import RegistroUseCase

router = APIRouter(prefix="/registros", tags=["Registros"], dependencies=[Depends(get_current_user)])


def _get_use_case(db: Session = Depends(get_db)) -> RegistroUseCase:
    return get_registro_use_case(db)


@router.get("", response_model=list[RegistroDetailResponse])
def listar_registros(use_case: RegistroUseCase = Depends(_get_use_case)):
    """Lista todos los registros con datos expandidos (marca, sucursal, aspirante)."""
    registros = use_case.get_all_with_details()
    return [
        RegistroDetailResponse(
            id=r.id,
            marca_id=r.marca_id,
            sucursal_id=r.sucursal_id,
            aspirante_id=r.aspirante_id,
            marca_nombre=r.marca_nombre,
            sucursal_nombre=r.sucursal_nombre,
            aspirante_nombre=r.aspirante_nombre,
            created_at=r.created_at,
            updated_at=r.updated_at,
        )
        for r in registros
    ]


@router.get("/{registro_id}", response_model=RegistroDetailResponse)
def obtener_registro(registro_id: int, use_case: RegistroUseCase = Depends(_get_use_case)):
    """Obtiene un registro por ID con datos expandidos."""
    registro = use_case.get_by_id(registro_id)
    if not registro:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    detalles = use_case.get_all_with_details()
    detalle = next((d for d in detalles if d.id == registro_id), None)
    if not detalle:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    return RegistroDetailResponse(
        id=detalle.id,
        marca_id=detalle.marca_id,
        sucursal_id=detalle.sucursal_id,
        aspirante_id=detalle.aspirante_id,
        marca_nombre=detalle.marca_nombre,
        sucursal_nombre=detalle.sucursal_nombre,
        aspirante_nombre=detalle.aspirante_nombre,
        created_at=detalle.created_at,
        updated_at=detalle.updated_at,
    )


@router.post("", response_model=RegistroResponse, status_code=201)
def crear_registro(dto: RegistroCreate, use_case: RegistroUseCase = Depends(_get_use_case)):
    """Crea un nuevo registro. Requiere marca_id, sucursal_id y aspirante_id válidos."""
    registro = use_case.create(
        marca_id=dto.marca_id,
        sucursal_id=dto.sucursal_id,
        aspirante_id=dto.aspirante_id,
    )
    if not registro:
        raise HTTPException(
            status_code=400,
            detail="Marca, Sucursal o Aspirante no encontrado. Verifique los IDs.",
        )
    return RegistroResponse(
        id=registro.id or 0,
        marca_id=registro.marca_id,
        sucursal_id=registro.sucursal_id,
        aspirante_id=registro.aspirante_id,
        created_at=registro.created_at,
        updated_at=registro.updated_at,
    )


@router.put("/{registro_id}", response_model=RegistroResponse)
def actualizar_registro(
    registro_id: int,
    dto: RegistroUpdate,
    use_case: RegistroUseCase = Depends(_get_use_case),
):
    """Actualiza un registro existente."""
    registro = use_case.update(
        registro_id=registro_id,
        marca_id=dto.marca_id,
        sucursal_id=dto.sucursal_id,
        aspirante_id=dto.aspirante_id,
    )
    if not registro:
        raise HTTPException(
            status_code=404,
            detail="Registro no encontrado o Marca/Sucursal/Aspirante inválidos.",
        )
    return RegistroResponse(
        id=registro.id or 0,
        marca_id=registro.marca_id,
        sucursal_id=registro.sucursal_id,
        aspirante_id=registro.aspirante_id,
        created_at=registro.created_at,
        updated_at=registro.updated_at,
    )


@router.delete("/{registro_id}", status_code=204)
def eliminar_registro(registro_id: int, use_case: RegistroUseCase = Depends(_get_use_case)):
    """Elimina un registro."""
    if not use_case.delete(registro_id):
        raise HTTPException(status_code=404, detail="Registro no encontrado")
