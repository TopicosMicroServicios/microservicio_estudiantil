from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.estudiante import Estudiante
from app.schemas.bloqueo import BloqueoCreate, BloqueoResponse, BloqueoUpdate
from app.auth import get_current_user
from app.crud import bloqueo as crud_bloqueo

router = APIRouter(prefix="/bloqueos", tags=["Bloqueos"])

@router.post("/", response_model=BloqueoResponse, status_code=status.HTTP_201_CREATED)
def create_bloqueo(bloqueo: BloqueoCreate, db: Session = Depends(get_db)):
    # Este endpoint debería estar protegido para administradores
    # Por ahora lo dejamos público para pruebas
    
    # Crear bloqueo
    db_bloqueo = crud_bloqueo.create_bloqueo(db, bloqueo)
    if not db_bloqueo:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    
    return db_bloqueo

@router.get("/estudiante/{registro_academico}", response_model=List[BloqueoResponse])
def read_bloqueos_estudiante(
    registro_academico: str, 
    db: Session = Depends(get_db)
):
    # Endpoint público, sin autenticación
    bloqueos = crud_bloqueo.get_bloqueos_by_estudiante(db, registro_academico)
    if not bloqueos:
        raise HTTPException(status_code=200, detail="El estudiante no tiene bloqueos")
    return bloqueos

@router.get("/{codigo_bloqueo}", response_model=BloqueoResponse)
def read_bloqueo(
    codigo_bloqueo: str, 
    db: Session = Depends(get_db),
):
    db_bloqueo = crud_bloqueo.get_bloqueo(db, codigo_bloqueo)
    if not db_bloqueo:
        raise HTTPException(status_code=404, detail="Bloqueo no encontrado")
    
    return db_bloqueo

@router.put("/{codigo_bloqueo}", response_model=BloqueoResponse)
def update_bloqueo(
    codigo_bloqueo: str, 
    bloqueo_update: BloqueoUpdate, 
    db: Session = Depends(get_db)
):
    # Este endpoint debería estar protegido para administradores
    db_bloqueo = crud_bloqueo.update_bloqueo(db, codigo_bloqueo, bloqueo_update)
    if not db_bloqueo:
        raise HTTPException(status_code=404, detail="Bloqueo no encontrado")
    
    return db_bloqueo

@router.get("/", response_model=List[BloqueoResponse])
def read_bloqueos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    # Endpoint para administradores - por ahora público
    return crud_bloqueo.get_bloqueos(db, skip, limit)