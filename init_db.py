import os
from database import engine, Base, SessionLocal
from models import Trabajador
from sqlalchemy.orm import Session

# Script para poblar la tabla de trabajadores con algunos datos de ejemplo

def crear_trabajadores():
    db: Session = SessionLocal()
    if db.query(Trabajador).count() == 0:
        trabajadores = [
            Trabajador(codigo_unico="ABC123", nombre="Juan Perez"),
            Trabajador(codigo_unico="DEF456", nombre="Maria Gomez"),
            Trabajador(codigo_unico="GHI789", nombre="Carlos Ruiz"),
        ]
        db.add_all(trabajadores)
        db.commit()
        print("Trabajadores de ejemplo creados.")
    else:
        print("Ya existen trabajadores en la base de datos.")
    db.close()

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    crear_trabajadores()
