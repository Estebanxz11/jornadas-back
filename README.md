
# Sistema de Gestión de Jornadas Laborales - Backend FastAPI

## ¿Qué se hizo?
Se desarrolló un backend en FastAPI que permite gestionar el registro de entrada y salida de trabajadores en una jornada laboral. El sistema almacena la información en una base de datos MySQL y expone endpoints para iniciar jornada, terminar jornada y consultar el estado actual. Se manejan errores como trabajador inexistente y doble inicio/fin de jornada.

### Funcionalidades principales
- Registro de trabajadores (tabla `trabajadores`)
- Registro de jornadas laborales (tabla `jornadas`)
- Endpoints REST para iniciar, terminar y consultar jornada
- Manejo de errores comunes
- Documentación automática con Swagger UI

## ¿Cómo levantar el proyecto?

### 1. Requisitos previos
- Python 3.10+
- MySQL instalado y corriendo

### 2. Clonar el repositorio y entrar a la carpeta del backend

### 3. Crear y activar un entorno virtual
```bash
python -m venv venv
venv\Scripts\activate  # En Windows
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Configurar la base de datos
Edita el archivo `.env` con los datos de conexión a MySQL. Ejemplo para root sin contraseña:
```
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_HOST=localhost
MYSQL_DB=jornadas
```

### 6. Crear la base de datos y tablas
Ejecuta este script en tu cliente MySQL:
```sql
CREATE DATABASE IF NOT EXISTS jornadas CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE jornadas;
CREATE TABLE IF NOT EXISTS trabajadores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo_unico VARCHAR(50) NOT NULL UNIQUE,
    nombre VARCHAR(100)
);
CREATE TABLE IF NOT EXISTS jornadas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    trabajador_id INT,
    hora_entrada DATETIME NOT NULL,
    hora_salida DATETIME,
    tiempo_total INT,
    FOREIGN KEY (trabajador_id) REFERENCES trabajadores(id)
);
```

### 7. Agregar trabajadores de ejemplo
Puedes usar este script SQL:
```sql
INSERT INTO trabajadores (codigo_unico, nombre) VALUES
('ABC123', 'Juan Perez'),
('DEF456', 'Maria Gomez'),
('GHI789', 'Carlos Ruiz');
```
O ejecutar:
```bash
python init_db.py
```

### 8. Levantar el servidor FastAPI
```bash
python -m uvicorn main:app --reload
```
El backend quedará disponible en http://127.0.0.1:8000

## ¿Cómo probar los endpoints?
1. Abre tu navegador en http://127.0.0.1:8000/docs
2. Usa la documentación interactiva para probar:
   - **POST /jornada/iniciar**: inicia jornada con un código_unico (ej: "ABC123")
   - **POST /jornada/terminar**: termina jornada con el mismo código_unico
   - **GET /jornada/actual**: consulta el estado actual de la jornada

## Escenarios de error manejados
- Código de trabajador inexistente (404)
- Intentar iniciar o terminar jornada dos veces el mismo día (400)

