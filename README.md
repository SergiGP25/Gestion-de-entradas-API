# Sistema de Registros - Marca, Sucursal, Aspirante

API REST desarrollada con **FastAPI**, **SQLAlchemy** y **Clean Architecture**, siguiendo principios **SOLID**.

## Estructura del Proyecto (Clean Architecture)

```
app/
├── api/                    # Capa de presentación (Interface Adapters)
│   ├── dependencies.py     # Inyección de dependencias
│   └── v1/
│       ├── endpoints/      # Endpoints REST
│       └── router.py
├── application/            # Capa de aplicación (Use Cases)
│   ├── dtos/               # Objetos de transferencia
│   └── use_cases/          # Casos de uso
├── core/                   # Configuración central
│   ├── config.py
│   └── database.py
├── domain/                 # Capa de dominio
│   ├── entities/           # Entidades de negocio
│   └── repositories/       # Interfaces (contratos)
├── infrastructure/         # Capa de infraestructura
│   └── database/
│       ├── models/         # Modelos SQLAlchemy
│       └── repositories/   # Implementaciones concretas
└── main.py
```

## Principios SOLID aplicados

- **S**ingle Responsibility: Cada clase tiene una única responsabilidad
- **O**pen/Closed: Extensible mediante interfaces sin modificar código existente
- **L**iskov Substitution: Los repositorios concretos sustituyen las interfaces
- **I**nterface Segregation: Interfaces pequeñas y enfocadas por entidad
- **D**ependency Inversion: Los use cases dependen de abstracciones (interfaces)

## Instalación

```bash
# Crear entorno virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

## Ejecución

```bash
# Opción 1: Con run.py
python run.py

# Opción 2: Con uvicorn directamente
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Documentación API

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/v1/marcas` | Listar marcas |
| GET | `/api/v1/marcas/{id}` | Obtener marca |
| POST | `/api/v1/marcas` | Crear marca |
| PUT | `/api/v1/marcas/{id}` | Actualizar marca |
| DELETE | `/api/v1/marcas/{id}` | Eliminar marca |
| GET | `/api/v1/sucursales` | Listar sucursales |
| ... | ... | CRUD completo para sucursales |
| GET | `/api/v1/aspirantes` | Listar aspirantes |
| ... | ... | CRUD completo para aspirantes |
| GET | `/api/v1/registros` | Listar registros (con datos expandidos) |
| POST | `/api/v1/registros` | Crear registro |
| ... | ... | CRUD completo para registros |

## Flujo para crear un registro

1. Crear **Marca** (ej: `POST /api/v1/marcas` con `{"nombre": "Mazda"}`)
2. Crear **Sucursal** (ej: `POST /api/v1/sucursales` con `{"nombre": "Chapinero"}`)
3. Crear **Aspirante** (ej: `POST /api/v1/aspirantes` con `{"nombre_completo": "David Sandoval"}`)
4. Crear **Registro** (ej: `POST /api/v1/registros` con `{"marca_id": 1, "sucursal_id": 1, "aspirante_id": 1}`)

## Base de datos

Por defecto usa **SQLite** (`registros.db`). Para cambiar a PostgreSQL o MySQL, configura `DATABASE_URL` en `.env`.
