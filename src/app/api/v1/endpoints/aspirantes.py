"""Endpoints para Aspirantes."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, get_aspirante_use_case
from app.api.v1.deps import get_current_user
from app.application.dtos.aspirante import AspiranteCreate, AspiranteResponse, AspiranteUpdate
from app.application.use_cases.aspirante_use_case import AspiranteUseCase

router = APIRouter(prefix="/aspirantes", tags=["Aspirantes"], dependencies=[Depends(get_current_user)])


def _get_use_case(db: Session = Depends(get_db)) -> AspiranteUseCase:
    return get_aspirante_use_case(db)


@router.get("", response_model=list[AspiranteResponse])
def listar_aspirantes(use_case: AspiranteUseCase = Depends(_get_use_case)):
    """Lista todos los aspirantes."""
    aspirantes = use_case.get_all()
    return [
        AspiranteResponse(
            id=a.id or 0,
            nombre_completo=a.nombre_completo,
            created_at=a.created_at,
        )
        for a in aspirantes
    ]


@router.get("/{aspirante_id}", response_model=AspiranteResponse)
def obtener_aspirante(aspirante_id: int, use_case: AspiranteUseCase = Depends(_get_use_case)):
    """Obtiene un aspirante por ID."""
    aspirante = use_case.get_by_id(aspirante_id)
    if not aspirante:
        raise HTTPException(status_code=404, detail="Aspirante no encontrado")
    return AspiranteResponse(
        id=aspirante.id or 0,
        nombre_completo=aspirante.nombre_completo,
        created_at=aspirante.created_at,
    )


@router.post("", response_model=AspiranteResponse, status_code=201)
def crear_aspirante(dto: AspiranteCreate, use_case: AspiranteUseCase = Depends(_get_use_case)):
    """Crea un nuevo aspirante."""
    aspirante = use_case.create(nombre_completo=dto.nombre_completo)
    return AspiranteResponse(
        id=aspirante.id or 0,
        nombre_completo=aspirante.nombre_completo,
        created_at=aspirante.created_at,
    )


@router.put("/{aspirante_id}", response_model=AspiranteResponse)
def actualizar_aspirante(
    aspirante_id: int,
    dto: AspiranteUpdate,
    use_case: AspiranteUseCase = Depends(_get_use_case),
):
    """Actualiza un aspirante existente."""
    aspirante = use_case.update(aspirante_id=aspirante_id, nombre_completo=dto.nombre_completo)
    if not aspirante:
        raise HTTPException(status_code=404, detail="Aspirante no encontrado")
    return AspiranteResponse(
        id=aspirante.id or 0,
        nombre_completo=aspirante.nombre_completo,
        created_at=aspirante.created_at,
    )


@router.delete("/{aspirante_id}", status_code=204)
def eliminar_aspirante(aspirante_id: int, use_case: AspiranteUseCase = Depends(_get_use_case)):
    """Elimina un aspirante."""
    if not use_case.delete(aspirante_id):
        raise HTTPException(status_code=404, detail="Aspirante no encontrado")
