from sqlalchemy.orm import Session
from app.models.estudiante import Estudiante
from app.schemas.estudiante import EstudianteCreate, EstudianteUpdate
from app.auth import get_password_hash

def get_estudiante(db: Session, registro_academico: str):
    return db.query(Estudiante).filter(Estudiante.registro_academico == registro_academico).first()

def get_estudiante_by_ci(db: Session, ci: str):
    return db.query(Estudiante).filter(Estudiante.ci == ci).first()

def get_estudiantes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Estudiante).offset(skip).limit(limit).all()

def create_estudiante(db: Session, estudiante: EstudianteCreate):
    estudiante_data = estudiante.dict()
    estudiante_data["contrasena"] = get_password_hash(estudiante.contrasena)
    
    db_estudiante = Estudiante(**estudiante_data)
    db.add(db_estudiante)
    db.commit()
    db.refresh(db_estudiante)
    return db_estudiante

def update_estudiante(db: Session, registro_academico: str, estudiante_update: EstudianteUpdate):
    db_estudiante = db.query(Estudiante).filter(Estudiante.registro_academico == registro_academico).first()
    if not db_estudiante:
        return None
    
    update_data = estudiante_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_estudiante, field, value)
    
    db.commit()
    db.refresh(db_estudiante)
    return db_estudiante

def delete_estudiante(db: Session, registro_academico: str):
    db_estudiante = db.query(Estudiante).filter(Estudiante.registro_academico == registro_academico).first()
    if not db_estudiante:
        return None
    
    db.delete(db_estudiante)
    db.commit()
    return db_estudiante