from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class JornadaIniciarRequest(BaseModel):
    codigo_unico: str

class JornadaTerminarRequest(BaseModel):
    codigo_unico: str

class JornadaResponse(BaseModel):
    trabajador: str
    hora_entrada: datetime
    hora_salida: Optional[datetime]
    tiempo_total: Optional[int]  # segundos

class ErrorResponse(BaseModel):
    detail: str
