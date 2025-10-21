from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, estudiantes, pagos, bloqueos
from app.database import engine, Base
# Import all models to ensure they are registered with SQLAlchemy
from app.models import estudiante, pago, bloqueo

# Crear las tablas en la base de datos (solo las que no existen)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Microservicio Estudiantil",
    description="API para gestión de estudiantes, pagos y bloqueos",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios específicos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(auth.router)
app.include_router(estudiantes.router)
app.include_router(pagos.router)
app.include_router(bloqueos.router)

@app.get("/")
def read_root():
    return {"message": "Microservicio Estudiantil - API funcionando correctamente"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "microservicio_estudiantil"}