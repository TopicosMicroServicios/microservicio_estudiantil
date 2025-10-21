from sqlalchemy.orm import Session
from app.models.bloqueo import Bloqueo
from app.models.estudiante import Estudiante
from app.schemas.bloqueo import BloqueoCreate, BloqueoUpdate

def generate_codigo_bloqueo(db: Session):
    last_bloqueo = db.query(Bloqueo).order_by(Bloqueo.codigo_bloqueo.desc()).first()
    if last_bloqueo:
        last_number = int(last_bloqueo.codigo_bloqueo[1:])  # Quitar la 'B' del inicio
        new_number = last_number + 1
    else:
        new_number = 1
    return f"B{new_number:05d}"

def get_bloqueo(db: Session, codigo_bloqueo: str):
    return db.query(Bloqueo).filter(Bloqueo.codigo_bloqueo == codigo_bloqueo).first()

def get_bloqueos_by_estudiante(db: Session, registro_academico: str):
    return db.query(Bloqueo).filter(Bloqueo.registro_academico == registro_academico).all()

def get_bloqueos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Bloqueo).offset(skip).limit(limit).all()

def create_bloqueo(db: Session, bloqueo: BloqueoCreate):
    # Verificar que el estudiante existe
    estudiante = db.query(Estudiante).filter(Estudiante.registro_academico == bloqueo.registro_academico).first()
    if not estudiante:
        return None
    
    # Crear bloqueo
    bloqueo_data = bloqueo.dict()
    bloqueo_data["codigo_bloqueo"] = generate_codigo_bloqueo(db)
    
    db_bloqueo = Bloqueo(**bloqueo_data)
    db.add(db_bloqueo)
    db.commit()
    db.refresh(db_bloqueo)
    return db_bloqueo

def update_bloqueo(db: Session, codigo_bloqueo: str, bloqueo_update: BloqueoUpdate):
    db_bloqueo = db.query(Bloqueo).filter(Bloqueo.codigo_bloqueo == codigo_bloqueo).first()
    if not db_bloqueo:
        return None
    
    update_data = bloqueo_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_bloqueo, field, value)
    
    db.commit()
    db.refresh(db_bloqueo)
    return db_bloqueo