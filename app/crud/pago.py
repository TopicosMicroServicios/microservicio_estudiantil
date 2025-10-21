from sqlalchemy.orm import Session
from app.models.pago import Pago
from app.models.estudiante import Estudiante
from app.schemas.pago import PagoCreate

def generate_codigo_pago(db: Session):
    last_pago = db.query(Pago).order_by(Pago.codigo_pago.desc()).first()
    if last_pago:
        last_number = int(last_pago.codigo_pago[1:])  # Quitar la 'P' del inicio
        new_number = last_number + 1
    else:
        new_number = 1
    return f"P{new_number:05d}"

def get_pago(db: Session, codigo_pago: str):
    return db.query(Pago).filter(Pago.codigo_pago == codigo_pago).first()

def get_pagos_by_estudiante(db: Session, registro_academico: str):
    return db.query(Pago).filter(Pago.registro_academico == registro_academico).all()

def get_pagos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Pago).offset(skip).limit(limit).all()

def create_pago(db: Session, pago: PagoCreate):
    # Verificar que el estudiante existe
    estudiante = db.query(Estudiante).filter(Estudiante.registro_academico == pago.registro_academico).first()
    if not estudiante:
        return None
    
    # Crear pago
    pago_data = pago.dict()
    pago_data["codigo_pago"] = generate_codigo_pago(db)
    
    db_pago = Pago(**pago_data)
    db.add(db_pago)
    db.commit()
    db.refresh(db_pago)
    return db_pago