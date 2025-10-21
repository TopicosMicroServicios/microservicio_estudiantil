from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.estudiante import EstudianteCreate, EstudianteResponse, EstudianteUpdate
from app.models.estudiante import Estudiante
from app.auth import get_current_user
from app.crud import estudiante as crud_estudiante

router = APIRouter(prefix="/estudiantes", tags=["Estudiantes"])

@router.post("/", response_model=EstudianteResponse, status_code=status.HTTP_201_CREATED)
def create_estudiante(estudiante: EstudianteCreate, db: Session = Depends(get_db)):
    # Verificar si ya existe un estudiante con ese registro académico
    db_estudiante = crud_estudiante.get_estudiante(db, estudiante.registro_academico)
    if db_estudiante:
        raise HTTPException(status_code=400, detail="Registro académico ya existe")
    
    # Verificar CI único
    if estudiante.ci:
        db_ci = crud_estudiante.get_estudiante_by_ci(db, estudiante.ci)
        if db_ci:
            raise HTTPException(status_code=400, detail="CI ya existe")
    
    # Crear estudiante
    return crud_estudiante.create_estudiante(db, estudiante)

@router.get("/me", response_model=EstudianteResponse)
def read_estudiante_me(current_user: Estudiante = Depends(get_current_user)):
    return current_user

@router.get("/{registro_academico}", response_model=EstudianteResponse)
def read_estudiante(registro_academico: str, db: Session = Depends(get_db)):
    db_estudiante = crud_estudiante.get_estudiante(db, registro_academico)
    if not db_estudiante:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return db_estudiante

@router.get("/", response_model=List[EstudianteResponse])
def read_estudiantes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_estudiante.get_estudiantes(db, skip, limit)

@router.put("/{registro_academico}", response_model=EstudianteResponse)
def update_estudiante(
    registro_academico: str, 
    estudiante_update: EstudianteUpdate, 
    db: Session = Depends(get_db),
    current_user: Estudiante = Depends(get_current_user)
):
    # Solo el propio estudiante puede actualizar sus datos
    if current_user.registro_academico != registro_academico:
        raise HTTPException(status_code=403, detail="No autorizado para actualizar este estudiante")
    
    db_estudiante = crud_estudiante.update_estudiante(db, registro_academico, estudiante_update)
    if not db_estudiante:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    
    return db_estudiante

@router.delete("/{registro_academico}")
def delete_estudiante(
    registro_academico: str, 
    db: Session = Depends(get_db),
    current_user: Estudiante = Depends(get_current_user)
):
    # Solo el propio estudiante puede eliminar sus datos (o implementar roles admin)
    if current_user.registro_academico != registro_academico:
        raise HTTPException(status_code=403, detail="No autorizado para eliminar este estudiante")
    
    db_estudiante = crud_estudiante.delete_estudiante(db, registro_academico)
    if not db_estudiante:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    
    return {"message": "Estudiante eliminado exitosamente"}