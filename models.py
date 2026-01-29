from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Interval
from sqlalchemy.orm import relationship
from database import Base
import datetime

class Trabajador(Base):
    __tablename__ = "trabajadores"
    id = Column(Integer, primary_key=True, index=True)
    codigo_unico = Column(String(50), unique=True, index=True, nullable=False)
    nombre = Column(String(100), nullable=True)
    jornadas = relationship("Jornada", back_populates="trabajador")

class Jornada(Base):
    __tablename__ = "jornadas"
    id = Column(Integer, primary_key=True, index=True)
    trabajador_id = Column(Integer, ForeignKey("trabajadores.id"))
    hora_entrada = Column(DateTime, nullable=False)
    hora_salida = Column(DateTime, nullable=True)
    tiempo_total = Column(Integer, nullable=True)  # segundos
    trabajador = relationship("Trabajador", back_populates="jornadas")
