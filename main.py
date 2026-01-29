from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import models, schemas
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Gestión de Jornadas Laborales")

# CORS para desarrollo frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/jornada/iniciar", response_model=schemas.JornadaResponse, responses={404: {"model": schemas.ErrorResponse}, 400: {"model": schemas.ErrorResponse}})
def iniciar_jornada(request: schemas.JornadaIniciarRequest, db: Session = Depends(get_db)):
    trabajador = db.query(models.Trabajador).filter_by(codigo_unico=request.codigo_unico).first()
    if not trabajador:
        raise HTTPException(status_code=404, detail="Trabajador no encontrado")
    hoy = datetime.now().date()
    jornada = db.query(models.Jornada).filter(models.Jornada.trabajador_id==trabajador.id, models.Jornada.hora_entrada>=datetime.combine(hoy, datetime.min.time())).first()
    if jornada:
        raise HTTPException(status_code=400, detail="Ya existe una jornada iniciada hoy")
    nueva_jornada = models.Jornada(trabajador_id=trabajador.id, hora_entrada=datetime.now())
    db.add(nueva_jornada)
    db.commit()
    db.refresh(nueva_jornada)
    return schemas.JornadaResponse(
        trabajador=trabajador.codigo_unico,
        hora_entrada=nueva_jornada.hora_entrada,
        hora_salida=nueva_jornada.hora_salida,
        tiempo_total=nueva_jornada.tiempo_total
    )

@app.post("/jornada/terminar", response_model=schemas.JornadaResponse, responses={404: {"model": schemas.ErrorResponse}, 400: {"model": schemas.ErrorResponse}})
def terminar_jornada(request: schemas.JornadaTerminarRequest, db: Session = Depends(get_db)):
    trabajador = db.query(models.Trabajador).filter_by(codigo_unico=request.codigo_unico).first()
    if not trabajador:
        raise HTTPException(status_code=404, detail="Trabajador no encontrado")
    hoy = datetime.now().date()
    jornada = db.query(models.Jornada).filter(models.Jornada.trabajador_id==trabajador.id, models.Jornada.hora_entrada>=datetime.combine(hoy, datetime.min.time()), models.Jornada.hora_salida==None).first()
    if not jornada:
        raise HTTPException(status_code=400, detail="No hay jornada activa para terminar hoy")
    jornada.hora_salida = datetime.now()
    jornada.tiempo_total = int((jornada.hora_salida - jornada.hora_entrada).total_seconds())
    db.commit()
    db.refresh(jornada)
    return schemas.JornadaResponse(
        trabajador=trabajador.codigo_unico,
        hora_entrada=jornada.hora_entrada,
        hora_salida=jornada.hora_salida,
        tiempo_total=jornada.tiempo_total
    )

@app.get("/jornada/actual", response_model=schemas.JornadaResponse, responses={404: {"model": schemas.ErrorResponse}})
def jornada_actual(codigo_unico: str, db: Session = Depends(get_db)):
    trabajador = db.query(models.Trabajador).filter_by(codigo_unico=codigo_unico).first()
    if not trabajador:
        raise HTTPException(status_code=404, detail="Trabajador no encontrado")
    hoy = datetime.now().date()
    jornada = db.query(models.Jornada).filter(models.Jornada.trabajador_id==trabajador.id, models.Jornada.hora_entrada>=datetime.combine(hoy, datetime.min.time())).order_by(models.Jornada.hora_entrada.desc()).first()
    if not jornada:
        raise HTTPException(status_code=404, detail="No hay jornada registrada hoy")
    tiempo_total = jornada.tiempo_total
    if not jornada.hora_salida:
        tiempo_total = int((datetime.now() - jornada.hora_entrada).total_seconds())
    return schemas.JornadaResponse(
        trabajador=trabajador.codigo_unico,
        hora_entrada=jornada.hora_entrada,
        hora_salida=jornada.hora_salida,
        tiempo_total=tiempo_total
    )
