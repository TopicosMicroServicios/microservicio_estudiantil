from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.estudiante import Estudiante
from app.schemas.pago import PagoCreate, PagoResponse
from app.auth import get_current_user
from app.crud import pago as crud_pago

router = APIRouter(prefix="/pagos", tags=["Pagos"])

@router.post("/", response_model=PagoResponse, status_code=status.HTTP_201_CREATED)
def create_pago(
    pago: PagoCreate, 
    db: Session = Depends(get_db),
    current_user: Estudiante = Depends(get_current_user)
):
    # Solo puede crear pagos para sí mismo (o implementar roles admin)
    if current_user.registro_academico != pago.registro_academico:
        raise HTTPException(status_code=403, detail="No autorizado para crear pago para otro estudiante")
    
    # Crear pago
    db_pago = crud_pago.create_pago(db, pago)
    if not db_pago:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    
    return db_pago

@router.get("/estudiante/{registro_academico}", response_model=List[PagoResponse])
def read_pagos_estudiante(
    registro_academico: str, 
    db: Session = Depends(get_db)
):
    # Endpoint público, sin autenticación
    pagos = crud_pago.get_pagos_by_estudiante(db, registro_academico)
    if not pagos:
        raise HTTPException(status_code=200, detail="El estudiante no tiene pagos")
    return pagos

@router.get("/{codigo_pago}", response_model=PagoResponse)
def read_pago(
    codigo_pago: str, 
    db: Session = Depends(get_db),
    current_user: Estudiante = Depends(get_current_user)
):
    db_pago = crud_pago.get_pago(db, codigo_pago)
    if not db_pago:
        raise HTTPException(status_code=404, detail="Pago no encontrado")
    
    # Solo puede ver sus propios pagos (o implementar roles admin)
    if current_user.registro_academico != db_pago.registro_academico:
        raise HTTPException(status_code=403, detail="No autorizado para ver este pago")
    
    return db_pago

@router.get("/", response_model=List[PagoResponse])
def read_pagos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    # Endpoint para administradores - por ahora público
    return crud_pago.get_pagos(db, skip, limit)